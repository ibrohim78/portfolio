from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, ListView, DetailView
from django.views import View
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.core.paginator import Paginator
from .models import Profile, Achievement, Skill, Project, Booking
from .forms import BookingForm
from .telegram_bot import send_telegram_notification

# Bosh sahifa - 1-usul: Funktsiya bilan
def home_view(request):
    try:
        profile = Profile.objects.first()
    except Exception:
        profile = None
    
    try:
        achievements = Achievement.objects.all()[:3]
    except Exception:
        achievements = []
    
    try:
        skills = Skill.objects.all()[:6]
    except Exception:
        skills = []
    
    try:
        projects = Project.objects.all()[:3]
    except Exception:
        projects = []
    
    context = {
        'profile': profile,
        'achievements': achievements,
        'skills': skills,
        'projects': projects,
    }
    
    return render(request, 'home.html', context)

# Bosh sahifa - 2-usul: Class View bilan
class HomeView(TemplateView):
    template_name = 'home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            profile = Profile.objects.first()
            context['profile'] = profile
            
            if profile:
                achievements = Achievement.objects.filter(profile=profile)[:3]
                skills = Skill.objects.filter(profile=profile)[:6]
            else:
                achievements = Achievement.objects.all()[:3]
                skills = Skill.objects.all()[:6]
                
            context['achievements'] = achievements
            context['skills'] = skills
        except Exception:
            context['profile'] = None
            context['achievements'] = []
            context['skills'] = []
        
        try:
            context['projects'] = Project.objects.all()[:3]
        except Exception:
            context['projects'] = []
        
        return context

# Loyihalar sahifasi - 1-usul: Funktsiya bilan
def projects_view(request):
    projects_list = Project.objects.all().order_by('-created_at')
    
    # Pagination
    paginator = Paginator(projects_list, 6)  # Har sahifada 6 ta loyiha
    page_number = request.GET.get('page')
    projects = paginator.get_page(page_number)
    
    context = {
        'projects': projects,
        'page_obj': projects,
        'is_paginated': projects.has_other_pages(),
    }
    
    return render(request, 'projects.html', context)

# Loyihalar sahifasi - 2-usul: Class View bilan
class ProjectsView(ListView):
    model = Project
    template_name = 'projects.html'
    context_object_name = 'projects'
    paginate_by = 6
    ordering = ['-created_at']

# Loyiha detal sahifasi
class ProjectDetailView(DetailView):
    model = Project
    template_name = 'project_detail.html'
    context_object_name = 'project'

# Profil sahifasi
def profile_view(request):
    try:
        profile = Profile.objects.first()
        if not profile:
            # Agar profil bo'lmasa, demo ma'lumotlar yaratamiz
            profile = {
                'name': 'Ism Familiya',
                'title': 'Full Stack Developer',
                'bio': '5+ yillik tajribaga ega dasturchi',
                'email': 'example@portfolio.com',
                'phone': '+998 90 123 45 67',
                'address': 'Tashkent, Uzbekistan'
            }
    except Exception:
        profile = {
            'name': 'Ism Familiya',
            'title': 'Full Stack Developer',
            'bio': '5+ yillik tajribaga ega dasturchi',
            'email': 'example@portfolio.com',
            'phone': '+998 90 123 45 67',
            'address': 'Tashkent, Uzbekistan'
        }
    
    return render(request, 'profile.html', {'profile': profile})

# Admin uchun bronlarni ko'rish (faqat adminlar uchun)
from django.contrib.auth.decorators import login_required, user_passes_test

def is_admin(user):
    return user.is_authenticated and user.is_staff

@login_required
@user_passes_test(is_admin)
def admin_bookings_view(request):
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'admin/bookings.html', {'bookings': bookings})

# Kontakt sahifasi
def contact_view(request):
    return render(request, 'contact.html')

# 404 xato sahifasi
def custom_404_view(request, exception):
    return render(request, '404.html', status=404)

# 500 xato sahifasi
def custom_500_view(request):
    return render(request, '500.html', status=500)

# Bron qilish sahifasi
def booking_view(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            try:
                booking = form.save()
                
                # Telegram xabarnomasi
                success = send_telegram_notification(booking)
                
                if success:
                    messages.success(request, 'Muvaffaqiyatli yuborildi!')
                else:
                    messages.warning(request, 'Xabar saqlandi, lekin Telegramga yuborilmadi.')
                
                return redirect('home')
                
            except Exception as e:
                messages.error(request, f'Xatolik yuz berdi: {str(e)}')
        else:
            messages.error(request, 'Iltimos, barcha maydonlarni to\'g\'ri to\'ldiring.')
    else:
        form = BookingForm()
    
    return render(request, 'booking.html', {'form': form})

# Class View (ixtiyoriy, agar ishlatmoqchi bo'lsangiz)
class BookingView(View):
    def get(self, request):
        form = BookingForm()
        return render(request, 'booking.html', {'form': form})
        
    def post(self, request):
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            send_telegram_notification(booking)
            return redirect('home')
        return render(request, 'booking.html', {'form': form})