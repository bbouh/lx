from django.urls import path
from assessment import views

app_name = 'assessment'

urlpatterns = [
    path(
        'exercise/<int:course_id>/<slug:chapter_slug>/<slug:exercise_slug>/',
        views.exercise_detail,
        name='exercise_detail'
    ),
    path(
        'exercise/<int:exercise_id>/submit/',
        views.submit_exercise,
        name='submit_exercise'
    ),
    path(
        'exercise/<int:exercise_id>/history/',
        views.exercise_history,
        name='exercise_history'
    ),
    path(
        'quiz/<int:course_id>/<slug:chapter_slug>/<slug:quiz_slug>/',
        views.quiz_detail,
        name='quiz_detail'
    ),
    path(
        'quiz/<int:course_id>/<slug:chapter_slug>/<slug:quiz_slug>/start/',
        views.quiz_start,
        name='quiz_start'
    ),
    path(
        'quiz/<int:attempt_id>/submit/',
        views.quiz_submit,
        name='quiz_submit'
    ),
    path(
        'quiz/<int:attempt_id>/result/',
        views.quiz_result,
        name='quiz_result'
    ),
    path(
        'quiz/<int:course_id>/<slug:chapter_slug>/<slug:quiz_slug>/history/',
        views.quiz_history,
        name='quiz_history'
    ),
]
