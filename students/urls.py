from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('students/', views.student_list, name='student_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/create/', views.student_create, name='student_create'),
    path('students/<int:pk>/update/', views.student_update, name='student_update'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),
    
    path('achievements/create/', views.achievement_create, name='achievement_create'),
    path('achievements/<int:pk>/update/', views.achievement_update, name='achievement_update'),
    path('achievements/<int:pk>/delete/', views.achievement_delete, name='achievement_delete'),
    path('achievements/<int:pk>/approve/', views.approve_achievement, name='approve_achievement'),
    path('achievements/<int:pk>/reject/', views.reject_achievement, name='reject_achievement'),
    path('features/', views.project_features, name='project_features'),
]
