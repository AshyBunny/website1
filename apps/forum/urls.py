from django.urls import path
from . import views

app_name = 'forum'

urlpatterns = [
    path('', views.ForumCategoryListView.as_view(), name='category_list'),
    path('category/<int:pk>/', views.ForumThreadListView.as_view(), name='thread_list'),
    path('thread/<int:pk>/', views.ForumThreadDetailView.as_view(), name='thread_detail'),
    path('category/create/', views.ForumCategoryCreateView.as_view(), name='category_create'),
    path('category/<int:pk>/thread/create/', views.ForumThreadCreateView.as_view(), name='thread_create'),
    path('thread/<int:pk>/post/create/', views.ForumPostCreateView.as_view(), name='post_create'),
    path('thread/<int:pk>/delete/', views.ForumThreadDeleteView.as_view(), name='thread_delete'),
    path('post/<int:pk>/delete/', views.ForumPostDeleteView.as_view(), name='post_delete'),
]