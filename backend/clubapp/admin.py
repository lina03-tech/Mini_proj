from django.contrib import admin
from .models import Announcement

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'posted_by', 'target_group', 'posted_at')
    search_fields = ('title', 'target_group')
    list_filter = ('target_group', 'posted_at')
