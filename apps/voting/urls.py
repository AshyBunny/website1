from django.urls import path
from . import views

app_name = 'voting'

urlpatterns = [
    path('', views.VoteListView.as_view(), name='list'),
    path('create/', views.VoteCreateView.as_view(), name='create'),
    path('<int:pk>/take/', views.VoteTakeView.as_view(), name='take'),
    path('<int:pk>/results/', views.VoteResultsView.as_view(), name='results'),
    path('<int:pk>/delete/', views.VoteDeleteView.as_view(), name='delete'),
]