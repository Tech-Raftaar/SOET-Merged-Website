from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin, TabularInline

from .models import Event, EventImage, Notice


@admin.register(Notice)
class NoticeAdmin(ModelAdmin):
    list_display = ('title', 'category', 'published_date', 'is_pinned', 'is_active')
    list_filter = ('category', 'is_pinned', 'is_active', 'published_date')
    list_editable = ('is_pinned', 'is_active')
    search_fields = ('title', 'summary')
    date_hierarchy = 'published_date'


class EventImageInline(TabularInline):
    model = EventImage
    extra = 2
    fields = ('image', 'caption', 'display_order')


@admin.register(Event)
class EventAdmin(ModelAdmin):
    list_display = ('cover_preview', 'title', 'category', 'event_date', 'venue', 'is_upcoming', 'is_featured_home', 'is_active')
    list_filter = ('category', 'is_upcoming', 'is_featured_home', 'is_active')
    list_editable = ('is_upcoming', 'is_featured_home', 'is_active')
    search_fields = ('title', 'venue', 'summary')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [EventImageInline]

    @admin.display(description='Cover')
    def cover_preview(self, obj):
        if obj.cover_image:
            return format_html(
                '<img src="{}" style="height:40px;width:64px;object-fit:cover;border-radius:6px;" />',
                obj.cover_image.url,
            )
        return '—'
