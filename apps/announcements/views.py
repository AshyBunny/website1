from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Announcement


# Миксин для проверки что пользователь является админом или модератором
class ModeratorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.profile.is_moderator_or_admin()


# Список всех объявлений — доступен всем
class AnnouncementListView(ListView):
    model = Announcement
    template_name = 'announcements/list.html'
    context_object_name = 'announcements'


# Детальный просмотр одного объявления
class AnnouncementDetailView(DetailView):
    model = Announcement
    template_name = 'announcements/detail.html'


# Создание — только модераторы и админы
class AnnouncementCreateView(LoginRequiredMixin, ModeratorRequiredMixin, CreateView):
    model = Announcement
    template_name = 'announcements/form.html'
    fields = ['title', 'content']
    success_url = reverse_lazy('announcements:list')

    # Автоматически ставим автора — текущего пользователя
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


# Редактирование — только модераторы и админы
class AnnouncementUpdateView(LoginRequiredMixin, ModeratorRequiredMixin, UpdateView):
    model = Announcement
    template_name = 'announcements/form.html'
    fields = ['title', 'content']
    success_url = reverse_lazy('announcements:list')


# Удаление — только модераторы и админы
class AnnouncementDeleteView(LoginRequiredMixin, ModeratorRequiredMixin, DeleteView):
    model = Announcement
    template_name = 'announcements/confirm_delete.html'
    success_url = reverse_lazy('announcements:list')