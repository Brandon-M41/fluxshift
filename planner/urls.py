from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('project/add/', views.project_add, name='project_add'),
    path('task/add/', views.task_add, name='task_add'),
]
