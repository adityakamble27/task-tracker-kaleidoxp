from django.urls import path
from .views import register, login, create_team, add_member, create_task, update_task_status, get_activity


urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('create-team/', create_team),
    path('add-member/', add_member),
    path('create-task/', create_task),
    path('update-task/', update_task_status),
    path('activity/<str:task_id>/', get_activity),
]