from django.contrib import admin
from accounts.models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'display_name', 'role', 'preferred_language', 'created_at']
    list_filter = ['role', 'preferred_language', 'created_at']
    search_fields = ['user__username', 'user__email', 'display_name', 'bio']
    raw_id_fields = ['user']
