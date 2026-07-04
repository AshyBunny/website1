from django.db import models
from django.contrib.auth.models import User


class Announcement(models.Model):
    # Заголовок 
    title = models.CharField(max_length=200)
    # Текст 
    content = models.TextField()
    # Кто создал 
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    # Дата создания
    created_at = models.DateTimeField(auto_now_add=True)
    # Дата обновления 
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Сортировка 
        ordering = ['-created_at']

    def __str__(self):
        return self.title