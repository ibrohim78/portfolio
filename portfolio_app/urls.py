from django.urls import path
from . import views
from .views import HomeView, ProjectsView, BookingView, ProjectDetailView

urlpatterns = [
    # 1-usul: Funktsiya bilan
    path('', views.home_view, name='home'),
    path('projects/', views.projects_view, name='projects'),
    path('booking/', views.booking_view, name='booking'),
    
    # 2-usul: Class View bilan (birini tanlang)
    # path('', HomeView.as_view(), name='home'),
    # path('projects/', ProjectsView.as_view(), name='projects'),
    # path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project_detail'),
    # path('booking/', BookingView.as_view(), name='booking'),
    
    # Qo'shimcha sahifalar
    path('profile/', views.profile_view, name='profile'),
    path('contact/', views.contact_view, name='contact'),
    
    # Admin sahifalari
    path('admin/bookings/', views.admin_bookings_view, name='admin_bookings'),
]