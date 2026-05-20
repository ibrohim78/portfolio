from django.db import models
from django.core.validators import URLValidator

class Profile(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ism")
    title = models.CharField(max_length=200, verbose_name="Mutaxassislik")
    bio = models.TextField(verbose_name="Bio")
    profile_image = models.ImageField(upload_to='profile/', verbose_name="Profil rasmi")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    address = models.CharField(max_length=200, verbose_name="Manzil")
    cv_file = models.FileField(upload_to='cv/', verbose_name="CV fayl", blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Profil"
        verbose_name_plural = "Profil"

class Achievement(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='achievements')
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    date = models.DateField(verbose_name="Sana")
    icon = models.CharField(max_length=50, default='fas fa-trophy', verbose_name="Icon")
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Yutuq"
        verbose_name_plural = "Yutuqlar"

class Skill(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100, verbose_name="Ko'nikma")
    percentage = models.IntegerField(verbose_name="Foiz", default=0)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Ko'nikma"
        verbose_name_plural = "Ko'nikmalar"

class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="Loyiha nomi")
    description = models.TextField(verbose_name="Loyiha tavsifi")
    image = models.ImageField(upload_to='projects/', verbose_name="Loyiha rasmi")
    technologies = models.CharField(max_length=200, verbose_name="Ishlatilgan texnologiyalar")
    project_url = models.URLField(blank=True, null=True, verbose_name="Loyiha havolasi")
    github_url = models.URLField(blank=True, null=True, verbose_name="GitHub havolasi")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Loyiha"
        verbose_name_plural = "Loyihalar"

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('cancelled', 'Bekor qilingan'),
        ('completed', 'Yakunlangan'),
    ]
    
    full_name = models.CharField(max_length=100, verbose_name="To'liq ism")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    project_type = models.CharField(max_length=200, verbose_name="Loyiha turi")
    description = models.TextField(verbose_name="Loyiha tavsifi")
    budget = models.CharField(max_length=100, verbose_name="Byudjet", blank=True, null=True)
    deadline = models.DateField(verbose_name="Muddat", blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holati")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.full_name} - {self.project_type}"
    
    class Meta:
        verbose_name = "Bron"
        verbose_name_plural = "Bronlar"
        ordering = ['-created_at']