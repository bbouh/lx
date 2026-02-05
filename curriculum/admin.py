from django.contrib import admin
from django.contrib.admin.actions import delete_selected
from curriculum.models import Course, Chapter, Lesson, LessonResource
from core.constants import ContentStatus


class WorkflowActionsMixin:
    """Mixin for adding workflow actions to admin"""
    
    def submit_for_review(self, request, queryset):
        """Submit selected items for review"""
        count = 0
        for obj in queryset:
            if obj.can_be_submitted():
                obj.submit_for_review(user=request.user)
                count += 1
        self.message_user(request, f'{count} items submitted for review.')
    
    submit_for_review.short_description = 'Submit for Review'
    submit_for_review.icon = '✓'
    
    def publish_selected(self, request, queryset):
        """Publish selected items"""
        count = 0
        for obj in queryset:
            if obj.can_be_published():
                obj.publish(user=request.user)
                count += 1
        self.message_user(request, f'{count} items published.')
    
    publish_selected.short_description = 'Publish Selected'
    publish_selected.icon = 'publish'
    
    def archive_selected(self, request, queryset):
        """Archive selected items"""
        count = 0
        for obj in queryset:
            if obj.status != ContentStatus.ARCHIVED:
                obj.archive(user=request.user)
                count += 1
        self.message_user(request, f'{count} items archived.')
    
    archive_selected.short_description = 'Archive Selected'
    archive_selected.icon = 'archive'
    
    def return_for_revision(self, request, queryset):
        """Return selected items for revision"""
        count = 0
        for obj in queryset:
            if obj.status == ContentStatus.IN_REVIEW:
                obj.return_for_revision(user=request.user)
                count += 1
        self.message_user(request, f'{count} items returned for revision.')
    
    return_for_revision.short_description = 'Return for Revision'
    return_for_revision.icon = '↩'
    
    def get_actions(self, request):
        """Remove delete action for non-superusers"""
        actions = super().get_actions(request)
        if not request.user.is_superuser:
            if 'delete_selected' in actions:
                del actions['delete_selected']
        return actions


@admin.register(Course)
class CourseAdmin(WorkflowActionsMixin, admin.ModelAdmin):
    list_display = ['title', 'slug', 'status', 'created_at', 'get_status_badge']
    list_filter = ['status', 'created_at']
    search_fields = ['title', 'description', 'slug']
    prepopulated_fields = {'slug': ('title',)}
    actions = ['submit_for_review', 'publish_selected', 'archive_selected', 'return_for_revision']
    
    def get_status_badge(self, obj):
        return obj.get_status_display_html()
    get_status_badge.short_description = 'Status'
    get_status_badge.allow_tags = True
    
    def get_readonly_fields(self, request, obj=None):
        readonly = ['created_at', 'updated_at']
        if obj and not request.user.is_superuser:
            if obj.status != ContentStatus.DRAFT:
                readonly.append('title')
                readonly.append('description')
        return readonly


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
    prepopulated_fields = {'slug': ('title',)}
    show_change_link = True
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Chapter)
class ChapterAdmin(WorkflowActionsMixin, admin.ModelAdmin):
    list_display = ['title', 'course', 'slug', 'order_index', 'status', 'get_status_badge']
    list_filter = ['course__title', 'status', 'created_at']
    search_fields = ['title', 'slug', 'summary']
    prepopulated_fields = {'slug': ('title',)}
    raw_id_fields = ['course']
    inlines = [LessonInline]
    actions = ['submit_for_review', 'publish_selected', 'archive_selected', 'return_for_revision']
    
    def get_status_badge(self, obj):
        return obj.get_status_display_html()
    get_status_badge.short_description = 'Status'
    get_status_badge.allow_tags = True


@admin.register(Lesson)
class LessonAdmin(WorkflowActionsMixin, admin.ModelAdmin):
    list_display = ['title', 'chapter', 'slug', 'order_index', 'estimated_minutes', 'status', 'get_status_badge']
    list_filter = ['chapter__course__title', 'chapter', 'status', 'created_at']
    search_fields = ['title', 'slug', 'content_body']
    prepopulated_fields = {'slug': ('title',)}
    raw_id_fields = ['chapter', 'prerequisites']
    filter_horizontal = ['prerequisites']
    actions = ['submit_for_review', 'publish_selected', 'archive_selected', 'return_for_revision']
    
    def get_status_badge(self, obj):
        return obj.get_status_display_html()
    get_status_badge.short_description = 'Status'
    get_status_badge.allow_tags = True


@admin.register(LessonResource)
class LessonResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'lesson', 'resource_type', 'order_index']
    list_filter = ['resource_type', 'lesson__chapter__course__title']
    search_fields = ['title']
    raw_id_fields = ['lesson']
