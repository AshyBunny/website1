from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy, reverse
from .models import ForumCategory, ForumThread, ForumPost


class ModeratorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.profile.is_moderator_or_admin()


# Список всех разделов форума
class ForumCategoryListView(ListView):
    model = ForumCategory
    template_name = 'forum/category_list.html'
    context_object_name = 'categories'


# Список тем в разделе
class ForumThreadListView(ListView):
    model = ForumThread
    template_name = 'forum/thread_list.html'
    context_object_name = 'threads'

    def get_queryset(self):
        return ForumThread.objects.filter(category_id=self.kwargs['pk'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = ForumCategory.objects.get(pk=self.kwargs['pk'])
        return context


# Просмотр темы с сообщениями
class ForumThreadDetailView(LoginRequiredMixin, DetailView):
    model = ForumThread
    template_name = 'forum/thread_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts'] = self.object.posts.all()
        return context


# Создание раздела — только модераторы и админы
class ForumCategoryCreateView(LoginRequiredMixin, ModeratorRequiredMixin, CreateView):
    model = ForumCategory
    template_name = 'forum/category_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('forum:category_list')


# Создание темы — только модераторы и админы
class ForumThreadCreateView(LoginRequiredMixin, ModeratorRequiredMixin, CreateView):
    model = ForumThread
    template_name = 'forum/thread_form.html'
    fields = ['title']

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.category_id = self.kwargs['pk']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('forum:thread_list', kwargs={'pk': self.kwargs['pk']})


# Создание сообщения — любой залогиненный пользователь
class ForumPostCreateView(LoginRequiredMixin, CreateView):
    model = ForumPost
    template_name = 'forum/post_form.html'
    fields = ['content']

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.thread_id = self.kwargs['pk']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('forum:thread_detail', kwargs={'pk': self.kwargs['pk']})


# Удаление темы — только модераторы и админы
class ForumThreadDeleteView(LoginRequiredMixin, ModeratorRequiredMixin, DeleteView):
    model = ForumThread
    template_name = 'forum/confirm_delete.html'

    def get_success_url(self):
        return reverse('forum:thread_list', kwargs={'pk': self.object.category_id})


# Удаление сообщения — только модераторы и админы
class ForumPostDeleteView(LoginRequiredMixin, ModeratorRequiredMixin, DeleteView):
    model = ForumPost
    template_name = 'forum/confirm_delete.html'

    def get_success_url(self):
        return reverse('forum:thread_detail', kwargs={'pk': self.object.thread_id})