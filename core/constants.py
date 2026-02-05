from django.db import models


class ContentStatus(models.TextChoices):
    DRAFT = 'draft', 'Draft'
    IN_REVIEW = 'in_review', 'In Review'
    PUBLISHED = 'published', 'Published'
    ARCHIVED = 'archived', 'Archived'


class ProgressStatus(models.TextChoices):
    NOT_STARTED = 'not_started', 'Not Started'
    IN_PROGRESS = 'in_progress', 'In Progress'
    COMPLETED = 'completed', 'Completed'


class QuestionType(models.TextChoices):
    MCQ = 'mcq', 'Multiple Choice'
    MULTI_SELECT = 'multi_select', 'Multi Select'
    TRUE_FALSE = 'true_false', 'True/False'
    SHORT_ANSWER = 'short_answer', 'Short Answer'


class ExerciseType(models.TextChoices):
    MCQ = 'mcq', 'Multiple Choice'
    SHORT_ANSWER = 'short_answer', 'Short Answer'
    COMMAND_PRACTICE = 'command_practice', 'Command Practice'
    SCENARIO = 'scenario', 'Scenario'


class Difficulty(models.TextChoices):
    EASY = 'easy', 'Easy'
    MEDIUM = 'medium', 'Medium'
    HARD = 'hard', 'Hard'


class UserRole(models.TextChoices):
    STUDENT = 'student', 'Student'
    AUTHOR = 'author', 'Author'
    REVIEWER = 'reviewer', 'Reviewer'
    ADMIN = 'admin', 'Admin'


class ContentReviewAction(models.TextChoices):
    SUBMITTED = 'submitted', 'Submitted for Review'
    REVIEWED = 'reviewed', 'Reviewed'
    PUBLISHED = 'published', 'Published'
    ARCHIVED = 'archived', 'Archived'
