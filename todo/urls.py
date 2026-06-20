from django.urls import path
from . import views

urlpatterns = [
    path("", views.tasks_list, name="tasks-list"),
    path("create/", views.create_task, name="create-task"),
    path("update/<int:id>/", views.update_task, name="update-task"),
    path("delete/<int:id>/", views.delete_task, name="delete-task"),
]
