from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from .models import Grade, Subject


class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.profile.is_admin()


# Список оценок всех студентов — доступен всем залогиненным
class GradeListView(LoginRequiredMixin, ListView):
    model = User
    template_name = 'diary/list.html'
    context_object_name = 'students'

    def get_queryset(self):
        return User.objects.filter(profile__role='user').prefetch_related('grades__subject')


# Создание оценки — только админы
class GradeCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Grade
    template_name = 'diary/form.html'
    fields = ['student', 'subject', 'grade', 'date', 'comment']
    success_url = reverse_lazy('diary:list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


# Редактирование оценки — только админы
class GradeUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Grade
    template_name = 'diary/form.html'
    fields = ['student', 'subject', 'grade', 'date', 'comment']
    success_url = reverse_lazy('diary:list')


# Удаление оценки — только админы
class GradeDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Grade
    template_name = 'diary/confirm_delete.html'
    success_url = reverse_lazy('diary:list')


# Создание предмета — только админы
class SubjectCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Subject
    template_name = 'diary/subject_form.html'
    fields = ['name']
    success_url = reverse_lazy('diary:list')