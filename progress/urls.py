from django.urls import path
from progress import views

app_name = 'progress'

urlpatterns = [
    path('enroll/<int:course_id>/', views.enroll_course, name='enroll_course'),
    path('dashboard/', views.progress_dashboard, name='progress_dashboard'),
    path('mark-complete/<int:lesson_id>/', views.mark_complete, name='mark_complete'),
    path('continue-learning/', views.continue_learning, name='continue_learning'),
]
