from django.urls import path
from . import views

urlpatterns = [
    path("todo/", views.TodoListView.as_view(), name="Tasks"), # List all tasks
    path("todo/<int:pk>/", views.TodoDetailView.as_view(), name="UDTask"), # Update or Delete task
]
