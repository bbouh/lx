from django.db import models
from django.utils.text import slugify
from core.models import BaseModel
from core.constants import ContentStatus


class Chapter(BaseModel):
    course = models.ForeignKey(
        'curriculum.Course',
        on_delete=models.CASCADE,
        related_name='chapters',
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220)
    order_index = models.PositiveIntegerField(default=0)
    summary = models.TextField(blank=True)

    class Meta:
        unique_together = [['course', 'slug']]
        ordering = ['order_index']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Lesson(BaseModel):
    chapter = models.ForeignKey(
        'curriculum.Chapter',
        on_delete=models.CASCADE,
        related_name='lessons',
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220)
    order_index = models.PositiveIntegerField(default=0)
    content_body = models.TextField(blank=True)
    estimated_minutes = models.PositiveIntegerField(default=10)
    prerequisites = models.ManyToManyField(
        'self',
        symmetrical=False,
        blank=True,
        related_name='dependent_lessons',
    )

    class Meta:
        unique_together = [['chapter', 'slug']]
        ordering = ['order_index']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class LessonResource(BaseModel):
    lesson = models.ForeignKey(
        'curriculum.Lesson',
        on_delete=models.CASCADE,
        related_name='resources',
    )
    RESOURCE_TYPES = [
        ('file', 'File'),
        ('link', 'Link'),
        ('image', 'Image'),
    ]
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES)
    title = models.CharField(max_length=200)
    url = models.URLField(blank=True)
    file = models.FileField(upload_to='resources/', blank=True)
    order_index = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order_index']

    def __str__(self):
        return self.title
