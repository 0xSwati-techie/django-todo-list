from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("task/<int:pk>/", views.task_detail, name="detail"),

    path("task/<int:pk>/edit/", views.edit_task, name="edit"),

    path("task/<int:pk>/delete/", views.delete_task, name="delete"),
    
    path("task/<int:pk>/complete/", views.complete_task, name="complete"),
]
