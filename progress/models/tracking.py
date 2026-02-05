from django.db import models
from django.utils import timezone
from core.models import BaseModel
from core.constants import ProgressStatus


class Enrollment(BaseModel):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    course = models.ForeignKey(
        'curriculum.Course',
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    enrolled_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = [['user', 'course']]

    def __str__(self):
        return f"{self.user.username} - {self.course.title}"


class LessonProgress(BaseModel):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        related_name='lesson_progresses',
    )
    lesson = models.ForeignKey(
        'curriculum.Lesson',
        on_delete=models.CASCADE,
        related_name='progresses',
    )
    status = models.CharField(
        max_length=20,
        choices=ProgressStatus.choices,
        default=ProgressStatus.NOT_STARTED,
    )
    completed_at = models.DateTimeField(null=True, blank=True)
    last_position = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        unique_together = [['user', 'lesson']]

    def __str__(self):
        return f"{self.user.username} - {self.lesson.title}"


class ExerciseAttempt(BaseModel):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        related_name='exercise_attempts',
    )
    exercise = models.ForeignKey(
        'assessment.Exercise',
        on_delete=models.CASCADE,
        related_name='attempts',
    )
    submitted_answer = models.TextField()
    is_correct = models.BooleanField(null=True)
    score = models.FloatField(null=True)
    feedback = models.TextField(blank=True)
    graded_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.exercise.title}"


class QuizAttempt(BaseModel):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        related_name='quiz_attempts',
    )
    quiz = models.ForeignKey(
        'assessment.Quiz',
        on_delete=models.CASCADE,
        related_name='attempts',
    )
    started_at = models.DateTimeField(default=timezone.now)
    submitted_at = models.DateTimeField(null=True, blank=True)
    total_score = models.FloatField(null=True)
    passed = models.BooleanField(null=True)

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title}"


class QuizAnswer(BaseModel):
    quiz_attempt = models.ForeignKey(
        QuizAttempt,
        on_delete=models.CASCADE,
        related_name='answers',
    )
    question = models.ForeignKey(
        'assessment.QuizQuestion',
        on_delete=models.CASCADE,
        related_name='answers',
    )
    selected_choices = models.ManyToManyField(
        'assessment.QuizChoice',
        blank=True,
        related_name='answers',
    )
    text_answer = models.TextField(blank=True)
    is_correct = models.BooleanField(null=True)
    score_awarded = models.FloatField(null=True)

    class Meta:
        unique_together = [['quiz_attempt', 'question']]

    def __str__(self):
        return f"Answer to {self.question.id}"
