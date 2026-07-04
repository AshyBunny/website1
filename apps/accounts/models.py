from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = [
        ('user', 'Користувач'),
        ('moderator', 'Модератор'),
        ('admin', 'Адміністратор'),    
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name = 'profile')
    role = models.CharField(max_length=20, choices = ROLE_CHOICES, default = 'user')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null = True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f'{self.user.username} - {self.role}'
    
    def is_admin(self):
        return self.role == 'admin'
    
    def is_moderator(self):
        return self.role == 'moderator'
    
    def is_moderator_or_admin(self):
        return self.role in ('moderator', 'admin')
