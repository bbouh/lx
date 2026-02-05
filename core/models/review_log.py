from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class ContentReviewLog(models.Model):
    """Audit trail for content workflow actions"""
    
    ACTION_CHOICES = [
        ('submitted', 'Submitted for Review'),
        ('approved', 'Approved/Published'),
        ('rejected', 'Rejected'),
        ('archived', 'Archived'),
        ('unpublished', 'Unpublished'),
        ('returned', 'Returned for Revision'),
    ]
    
    content_type = models.CharField(max_length=50)
    content_id = models.PositiveIntegerField()
    content_title = models.CharField(max_length=200)
    
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    
    performed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='review_logs'
    )
    
    reviewer_notes = models.TextField(blank=True)
    previous_status = models.CharField(max_length=20)
    new_status = models.CharField(max_length=20)
    
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['content_type', 'content_id']),
            models.Index(fields=['performed_by']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.content_title} - {self.action} by {self.performed_by}"
    
    @classmethod
    def log_action(cls, content, action, user, notes='', previous_status=None, new_status=None):
        """Helper method to log a workflow action"""
        from core.constants import ContentStatus
        
        return cls.objects.create(
            content_type=content.__class__.__name__,
            content_id=content.id,
            content_title=str(content),
            action=action,
            performed_by=user,
            reviewer_notes=notes,
            previous_status=previous_status or getattr(content, 'status', 'unknown'),
            new_status=new_status or getattr(content, 'status', 'unknown'),
        )
    
    @classmethod
    def get_history(cls, content):
        """Get review history for a content item"""
        return cls.objects.filter(
            content_type=content.__class__.__name__,
            content_id=content.id
        ).select_related('performed_by').order_by('-created_at')
