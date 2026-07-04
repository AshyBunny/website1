from django.urls import path
from . import views

app_name = 'diary'

urlpatterns = [
    path('', views.GradeListView.as_view(), name='list'),
    path('grade/create/', views.GradeCreateView.as_view(), name='grade_create'),
    path('grade/<int:pk>/edit/', views.GradeUpdateView.as_view(), name='grade_update'),
    path('grade/<int:pk>/delete/', views.GradeDeleteView.as_view(), name='grade_delete'),
    path('subject/create/', views.SubjectCreateView.as_view(), name='subject_create'),
]