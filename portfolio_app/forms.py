from django import forms
from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['full_name', 'email', 'phone', 'project_type', 'description', 'budget', 'deadline']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'To\'liq ismingiz'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email manzilingiz'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Telefon raqamingiz'
            }),
            'project_type': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Loyiha turi (masalan: Veb sayt, Mobil ilova)'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Loyihangiz haqida batafsil ma\'lumot bering...',
                'rows': 4
            }),
            'budget': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Byudjet (masalan: $1000, kelishiladi)'
            }),
            'deadline': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
        
        labels = {
            'full_name': 'To\'liq ism',
            'email': 'Email',
            'phone': 'Telefon',
            'project_type': 'Loyiha turi',
            'description': 'Loyiha tavsifi',
            'budget': 'Byudjet',
            'deadline': 'Muddat',
        }
    
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        # Telefon raqamini tekshirish
        if not phone:
            raise forms.ValidationError("Telefon raqamini kiriting.")
        return phone
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        # Email ni tekshirish
        if not email:
            raise forms.ValidationError("Email manzilini kiriting.")
        return email