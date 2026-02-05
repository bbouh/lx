from django.db import models
from core.constants import ContentStatus


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=ContentStatus.PUBLISHED)

    def published(self):
        return self.get_queryset()
