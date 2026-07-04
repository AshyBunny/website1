from django.views.generic import ListView, CreateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from .models import Vote, VoteChoice, VoteResponse


class ModeratorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.profile.is_moderator_or_admin()


# Список голосувань
class VoteListView(LoginRequiredMixin, ListView):
    model = Vote
    template_name = 'voting/list.html'
    context_object_name = 'votes'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        voted = VoteResponse.objects.filter(
            user=self.request.user
        ).values_list('vote_id', flat=True)
        context['voted_ids'] = list(voted)
        return context


# Голосування
class VoteTakeView(LoginRequiredMixin, View):
    def get(self, request, pk):
        vote = get_object_or_404(Vote, pk=pk)
        return render(request, 'voting/take.html', {'vote': vote})

    def post(self, request, pk):
        vote = get_object_or_404(Vote, pk=pk)
        choice_id = request.POST.get('choice')
        if choice_id:
            # Видаляємо старий голос якщо є
            VoteResponse.objects.filter(vote=vote, user=request.user).delete()
            VoteResponse.objects.create(
                vote=vote,
                user=request.user,
                choice_id=choice_id,
            )
        return redirect('voting:results', pk=pk)


# Результати голосування
class VoteResultsView(LoginRequiredMixin, View):
    def get(self, request, pk):
        vote = get_object_or_404(Vote, pk=pk)
        total = vote.responses.count()
        return render(request, 'voting/results.html', {
            'vote': vote,
            'total': total,
        })


# Створення голосування
class VoteCreateView(LoginRequiredMixin, ModeratorRequiredMixin, View):
    def get(self, request):
        return render(request, 'voting/form.html')

    def post(self, request):
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        choices = request.POST.getlist('choices')
        if title and choices:
            vote = Vote.objects.create(
                title=title,
                description=description,
                author=request.user,
            )
            for choice_text in choices:
                if choice_text.strip():
                    VoteChoice.objects.create(vote=vote, text=choice_text)
        return redirect('voting:list')


# Видалення голосування
class VoteDeleteView(LoginRequiredMixin, ModeratorRequiredMixin, DeleteView):
    model = Vote
    template_name = 'voting/confirm_delete.html'
    success_url = reverse_lazy('voting:list')
