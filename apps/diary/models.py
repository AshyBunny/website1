from django.db import models
from django.contrib.auth.models import User


class Subject(models.Model):
    # Предмет (математика, фізика і т.д.)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Grade(models.Model):
    GRADE_CHOICES = [(i, str(i)) for i in range(1, 13)]

    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.IntegerField(choices=GRADE_CHOICES)
    date = models.DateField()
    comment = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='grades_given')

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f'{self.student.username} - {self.subject} - {self.grade}'