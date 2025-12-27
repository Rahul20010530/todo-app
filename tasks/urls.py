from django.urls import path

from tasks.user_login import login_view, logout_view
from .views import (
    task_list_view,
    add_task_view,
    edit_task_view,
    task_api,
    task_update_api,
    delete_task_view
)

urlpatterns = [
    path("", task_list_view),
    path("login/", login_view),
    path("logout/", logout_view),
    
    
    path("add/", add_task_view),
    path("edit/<int:task_id>/", edit_task_view),
    path("api/tasks/", task_api),
    path("api/tasks/<int:task_id>/", task_update_api),
    path("delete/<int:task_id>/", delete_task_view),
]
