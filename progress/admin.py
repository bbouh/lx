from django.contrib import admin
from progress.models import (
    Enrollment, LessonProgress, ExerciseAttempt,
    QuizAttempt, QuizAnswer,
)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['user', 'course', 'status', 'enrolled_at']
    list_filter = ['status', 'course__title', 'enrolled_at']
    search_fields = ['user__username', 'user__email']
    raw_id_fields = ['user', 'course']


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'status', 'completed_at']
    list_filter = ['status', 'lesson__chapter__course__title', 'completed_at']
    search_fields = ['user__username', 'lesson__title']
    raw_id_fields = ['user', 'lesson']


@admin.register(ExerciseAttempt)
class ExerciseAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'exercise', 'is_correct', 'score', 'graded_at']
    list_filter = ['is_correct', 'exercise__chapter__course__title', 'graded_at']
    search_fields = ['user__username', 'exercise__title', 'submitted_answer']
    raw_id_fields = ['user', 'exercise']


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'passed', 'total_score', 'started_at', 'submitted_at']
    list_filter = ['passed', 'quiz__chapter__course__title', 'submitted_at']
    search_fields = ['user__username', 'quiz__title']
    raw_id_fields = ['user', 'quiz']


@admin.register(QuizAnswer)
class QuizAnswerAdmin(admin.ModelAdmin):
    list_display = ['quiz_attempt', 'question', 'is_correct', 'score_awarded']
    list_filter = ['is_correct', 'question__quiz__chapter__course__title']
    search_fields = ['text_answer']
    raw_id_fields = ['quiz_attempt', 'question']
    filter_horizontal = ['selected_choices']
