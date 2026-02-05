from django.db import models
from django.utils import timezone
from core.constants import ContentStatus


class BaseModel(models.Model):
    status = models.CharField(
        max_length=20,
        choices=ContentStatus.choices,
        default=ContentStatus.DRAFT,
    )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    def _log_workflow_action(self, action, user, notes=''):
        """Log workflow action to ContentReviewLog"""
        try:
            from core.models.review_log import ContentReviewLog
            ContentReviewLog.log_action(
                content=self,
                action=action,
                user=user,
                notes=notes,
            )
        except ImportError:
            pass

    def archive(self, user=None, notes=''):
        """Archive the content"""
        previous_status = self.status
        self.status = ContentStatus.ARCHIVED
        self.save(update_fields=['status', 'updated_at'])
        if user:
            self._log_workflow_action('archived', user, notes)

    def publish(self, user=None, notes=''):
        """Publish the content"""
        previous_status = self.status
        self.status = ContentStatus.PUBLISHED
        self.save(update_fields=['status', 'updated_at'])
        if user:
            self._log_workflow_action('approved', user, notes)

    def submit_for_review(self, user=None, notes=''):
        """Submit content for review"""
        if self.status != ContentStatus.DRAFT:
            raise ValueError("Only draft content can be submitted for review")
        self.status = ContentStatus.IN_REVIEW
        self.save(update_fields=['status', 'updated_at'])
        if user:
            self._log_workflow_action('submitted', user, notes)

    def return_for_revision(self, user=None, notes=''):
        """Return content for revision (from in_review to draft)"""
        if self.status != ContentStatus.IN_REVIEW:
            raise ValueError("Only content in review can be returned")
        previous_status = self.status
        self.status = ContentStatus.DRAFT
        self.save(update_fields=['status', 'updated_at'])
        if user:
            self._log_workflow_action('returned', user, notes)

    def unpublish(self, user=None, notes=''):
        """Unpublish content (move back to draft)"""
        if self.status != ContentStatus.PUBLISHED:
            raise ValueError("Only published content can be unpublished")
        self.status = ContentStatus.DRAFT
        self.save(update_fields=['status', 'updated_at'])
        if user:
            self._log_workflow_action('unpublished', user, notes)

    def reject(self, user=None, notes=''):
        """Reject content (move back to draft with notes)"""
        if self.status != ContentStatus.IN_REVIEW:
            raise ValueError("Only content in review can be rejected")
        self.status = ContentStatus.DRAFT
        self.save(update_fields=['status', 'updated_at'])
        if user:
            self._log_workflow_action('rejected', user, notes)

    def can_be_edited(self):
        """Check if content can be edited"""
        return self.status in [ContentStatus.DRAFT]

    def can_be_submitted(self):
        """Check if content can be submitted for review"""
        return self.status == ContentStatus.DRAFT

    def can_be_published(self):
        """Check if content can be published"""
        return self.status == ContentStatus.IN_REVIEW

    def is_published(self):
        """Check if content is published"""
        return self.status == ContentStatus.PUBLISHED

    def is_draft(self):
        """Check if content is draft"""
        return self.status == ContentStatus.DRAFT

    def is_in_review(self):
        """Check if content is in review"""
        return self.status == ContentStatus.IN_REVIEW

    def is_archived(self):
        """Check if content is archived"""
        return self.status == ContentStatus.ARCHIVED

    def get_status_display_html(self):
        """Get status with HTML badge"""
        status_classes = {
            ContentStatus.DRAFT: 'badge-secondary',
            ContentStatus.IN_REVIEW: 'badge-warning',
            ContentStatus.PUBLISHED: 'badge-success',
            ContentStatus.ARCHIVED: 'badge-dark',
        }
        status_labels = {
            ContentStatus.DRAFT: 'Draft',
            ContentStatus.IN_REVIEW: 'In Review',
            ContentStatus.PUBLISHED: 'Published',
            ContentStatus.ARCHIVED: 'Archived',
        }
        return f'<span class="badge {status_classes.get(self.status, "")}">{status_labels.get(self.status, self.status)}</span>'
