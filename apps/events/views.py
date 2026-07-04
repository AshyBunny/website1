from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Event


class ModeratorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.profile.is_moderator_or_admin()


# Список всех событий
class EventListView(ListView):
    model = Event
    template_name = 'events/list.html'
    context_object_name = 'events'


# Детальный просмотр события
class EventDetailView(DetailView):
    model = Event
    template_name = 'events/detail.html'


# Создание события — только модераторы и админы
class EventCreateView(LoginRequiredMixin, ModeratorRequiredMixin, CreateView):
    model = Event
    template_name = 'events/form.html'
    fields = ['title', 'description', 'start_date', 'end_date', 'location']
    success_url = reverse_lazy('events:list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


# Редактирование события
class EventUpdateView(LoginRequiredMixin, ModeratorRequiredMixin, UpdateView):
    model = Event
    template_name = 'events/form.html'
    fields = ['title', 'description', 'start_date', 'end_date', 'location']
    success_url = reverse_lazy('events:list')


# Удаление события
class EventDeleteView(LoginRequiredMixin, ModeratorRequiredMixin, DeleteView):
    model = Event
    template_name = 'events/confirm_delete.html'
    success_url = reverse_lazy('events:list')