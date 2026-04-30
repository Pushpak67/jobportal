from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job_list'),

    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('applications/', views.my_applications, name='my_applications'),
    path('notifications/', views.notifications_view, name='notifications'),
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('accept/<int:app_id>/', views.accept_application),
    path('reject/<int:app_id>/', views.reject_application),
    path('applications/update-status/<int:app_id>/', views.update_application_status, name='update_status'),
    path('applications/update-status/<int:app_id>/', views.update_application_status, name='update_status'),
    path('applications/status/<int:app_id>/<str:status>/', views.update_application_status, name='update_status'),
    path('my-applications/', views.my_applications, name='my_applications'),
]