from django.contrib import admin
from assessment.models import (
    Exercise, ExerciseChoice, ExerciseEvaluationRule,
    Quiz, QuizQuestion, QuizChoice,
)
from core.constants import ContentStatus


class WorkflowActionsMixin:
    """Mixin for adding workflow actions to admin"""
    
    def submit_for_review(self, request, queryset):
        count = 0
        for obj in queryset:
            if obj.can_be_submitted():
                obj.submit_for_review(user=request.user)
                count += 1
        self.message_user(request, f'{count} items submitted for review.')
    submit_for_review.short_description = 'Submit for Review'
    
    def publish_selected(self, request, queryset):
        count = 0
        for obj in queryset:
            if obj.can_be_published():
                obj.publish(user=request.user)
                count += 1
        self.message_user(request, f'{count} items published.')
    publish_selected.short_description = 'Publish Selected'
    
    def archive_selected(self, request, queryset):
        count = 0
        for obj in queryset:
            if obj.status != ContentStatus.ARCHIVED:
                obj.archive(user=request.user)
                count += 1
        self.message_user(request, f'{count} items archived.')
    archive_selected.short_description = 'Archive Selected'
    
    def return_for_revision(self, request, queryset):
        count = 0
        for obj in queryset:
            if obj.status == ContentStatus.IN_REVIEW:
                obj.return_for_revision(user=request.user)
                count += 1
        self.message_user(request, f'{count} items returned for revision.')
    return_for_revision.short_description = 'Return for Revision'
    
    def get_actions(self, request):
        actions = super().get_actions(request)
        if not request.user.is_superuser:
            if 'delete_selected' in actions:
                del actions['delete_selected']
        return actions


class ExerciseChoiceInline(admin.TabularInline):
    model = ExerciseChoice
    extra = 1
    min_num = 2


class ExerciseEvaluationRuleInline(admin.TabularInline):
    model = ExerciseEvaluationRule
    extra = 0
    min_num = 1


@admin.register(Exercise)
class ExerciseAdmin(WorkflowActionsMixin, admin.ModelAdmin):
    list_display = ['title', 'chapter', 'lesson', 'exercise_type', 'difficulty', 'order_index', 'status', 'get_status_badge']
    list_filter = ['exercise_type', 'difficulty', 'chapter__course__title', 'status']
    search_fields = ['title', 'prompt']
    raw_id_fields = ['chapter', 'lesson']
    inlines = [ExerciseChoiceInline, ExerciseEvaluationRuleInline]
    actions = ['submit_for_review', 'publish_selected', 'archive_selected', 'return_for_revision']
    
    def get_status_badge(self, obj):
        return obj.get_status_display_html()
    get_status_badge.short_description = 'Status'
    get_status_badge.allow_tags = True


class QuizChoiceInline(admin.TabularInline):
    model = QuizChoice
    extra = 1
    min_num = 2


class QuizQuestionInline(admin.TabularInline):
    model = QuizQuestion
    extra = 0
    min_num = 1
    show_change_link = True


@admin.register(Quiz)
class QuizAdmin(WorkflowActionsMixin, admin.ModelAdmin):
    list_display = ['title', 'chapter', 'order_index', 'time_limit_minutes', 'attempts_allowed', 'status', 'get_status_badge']
    list_filter = ['chapter__course__title', 'status']
    search_fields = ['title']
    raw_id_fields = ['chapter']
    inlines = [QuizQuestionInline]
    actions = ['submit_for_review', 'publish_selected', 'archive_selected', 'return_for_revision']
    
    def get_status_badge(self, obj):
        return obj.get_status_display_html()
    get_status_badge.short_description = 'Status'
    get_status_badge.allow_tags = True


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ['quiz', 'question_text', 'question_type', 'points', 'order_index']
    list_filter = ['question_type', 'quiz__chapter__course__title']
    search_fields = ['question_text', 'explanation']
    raw_id_fields = ['quiz']
    inlines = [QuizChoiceInline]


@admin.register(QuizChoice)
class QuizChoiceAdmin(admin.ModelAdmin):
    list_display = ['question', 'text', 'is_correct', 'order_index']
    list_filter = ['is_correct', 'question__quiz__chapter__course__title']
    search_fields = ['text']
    raw_id_fields = ['question']
