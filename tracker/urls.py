from django.urls import path
from .views import (
    dashboard, add_log, log_list,
    edit_log, delete_log, weekly_summary
)

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('logs/', log_list, name='log_list'),
    path('add/', add_log, name='add_log'),
    path('edit/<int:log_id>/', edit_log, name='edit_log'),
    path('delete/<int:log_id>/', delete_log, name='delete_log'),
    path('weekly/', weekly_summary, name='weekly_summary'),
]
