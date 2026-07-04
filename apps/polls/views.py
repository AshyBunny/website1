from django.views.generic import ListView, DetailView, CreateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views import View
from .models import Poll, PollQuestion, PollChoice, PollResponse


class ModeratorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.profile.is_moderator_or_admin()


# Список опросов
class PollListView(LoginRequiredMixin, ListView):
    model = Poll
    template_name = 'polls/list.html'
    context_object_name = 'polls'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Отмечаем какие опросы пользователь уже прошёл
        completed = PollResponse.objects.filter(
            user=self.request.user
        ).values_list('poll_id', flat=True).distinct()
        context['completed_polls'] = list(completed)
        return context


# Прохождение опроса — многоэтапный (по одному вопросу за раз)
class PollTakeView(LoginRequiredMixin, View):
    def get(self, request, pk):
        poll = get_object_or_404(Poll, pk=pk)
        # Берём номер текущего шага из сессии
        step = request.session.get(f'poll_{pk}_step', 0)
        questions = list(poll.questions.all())

        if step >= len(questions):
            return redirect('polls:results', pk=pk)

        question = questions[step]
        return render(request, 'polls/take.html', {
            'poll': poll,
            'question': question,
            'step': step + 1,
            'total': len(questions),
        })

    def post(self, request, pk):
        poll = get_object_or_404(Poll, pk=pk)
        step = request.session.get(f'poll_{pk}_step', 0)
        questions = list(poll.questions.all())
        question = questions[step]

        choice_id = request.POST.get('choice')
        if choice_id:
            # Удаляем старый ответ если есть (перепрохождение)
            PollResponse.objects.filter(
                poll=poll, user=request.user, question=question
            ).delete()
            PollResponse.objects.create(
                poll=poll,
                user=request.user,
                question=question,
                choice_id=choice_id,
            )
            request.session[f'poll_{pk}_step'] = step + 1

        return redirect('polls:take', pk=pk)


# Результаты опроса
class PollResultsView(LoginRequiredMixin, View):
    def get(self, request, pk):
        poll = get_object_or_404(Poll, pk=pk)
        # Сбрасываем шаг сессии
        request.session.pop(f'poll_{pk}_step', None)
        questions = poll.questions.prefetch_related('choices__pollresponse_set').all()
        return render(request, 'polls/results.html', {
            'poll': poll,
            'questions': questions,
        })


# Создание опроса — только модераторы и админы
class PollCreateView(LoginRequiredMixin, ModeratorRequiredMixin, CreateView):
    model = Poll
    template_name = 'polls/form.html'
    fields = ['title', 'description', 'is_active']
    success_url = reverse_lazy('polls:list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


# Удаление опроса
class PollDeleteView(LoginRequiredMixin, ModeratorRequiredMixin, DeleteView):
    model = Poll
    template_name = 'polls/confirm_delete.html'
    success_url = reverse_lazy('polls:list')


# Добавление вопроса к опросу
class PollQuestionCreateView(LoginRequiredMixin, ModeratorRequiredMixin, View):
    def get(self, request, pk):
        poll = get_object_or_404(Poll, pk=pk)
        return render(request, 'polls/question_form.html', {'poll': poll})

    def post(self, request, pk):
        poll = get_object_or_404(Poll, pk=pk)
        text = request.POST.get('text')
        choices = request.POST.getlist('choices')
        if text and choices:
            order = poll.questions.count()
            question = PollQuestion.objects.create(poll=poll, text=text, order=order)
            for choice_text in choices:
                if choice_text.strip():
                    PollChoice.objects.create(question=question, text=choice_text)
        return redirect('polls:list')