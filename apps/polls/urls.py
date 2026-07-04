from django.urls import path
from . import views

app_name = 'polls'

urlpatterns = [
    path('', views.PollListView.as_view(), name='list'),
    path('create/', views.PollCreateView.as_view(), name='create'),
    path('<int:pk>/take/', views.PollTakeView.as_view(), name='take'),
    path('<int:pk>/results/', views.PollResultsView.as_view(), name='results'),
    path('<int:pk>/delete/', views.PollDeleteView.as_view(), name='delete'),
    path('<int:pk>/question/add/', views.PollQuestionCreateView.as_view(), name='question_add'),
]