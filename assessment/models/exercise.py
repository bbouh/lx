from django.db import models
from django.utils.text import slugify
from core.models import BaseModel
from core.constants import ExerciseType, Difficulty


class Exercise(BaseModel):
    chapter = models.ForeignKey(
        'curriculum.Chapter',
        on_delete=models.CASCADE,
        related_name='exercises',
    )
    lesson = models.ForeignKey(
        'curriculum.Lesson',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='exercises',
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, blank=True)
    prompt = models.TextField()
    exercise_type = models.CharField(
        max_length=20,
        choices=ExerciseType.choices,
        default=ExerciseType.MCQ,
    )
    difficulty = models.CharField(
        max_length=20,
        choices=Difficulty.choices,
        default=Difficulty.EASY,
    )
    order_index = models.PositiveIntegerField(default=0)
    max_score = models.PositiveIntegerField(default=10)

    class Meta:
        unique_together = [['chapter', 'slug']]
        ordering = ['order_index']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class ExerciseChoice(BaseModel):
    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.CASCADE,
        related_name='choices',
    )
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    order_index = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order_index']

    def __str__(self):
        return self.text[:50]


class ExerciseEvaluationRule(BaseModel):
    RULE_TYPES = [
        ('regex_match', 'Regex Match'),
        ('contains_keywords', 'Contains Keywords'),
        ('exact_match', 'Exact Match'),
    ]
    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.CASCADE,
        related_name='evaluation_rules',
    )
    rule_type = models.CharField(max_length=20, choices=RULE_TYPES)
    rule_value = models.TextField()
    feedback_if_fail = models.TextField(blank=True)
    score_weight = models.FloatField(default=1.0)

    def __str__(self):
        return f"{self.exercise.title} - {self.rule_type}"
