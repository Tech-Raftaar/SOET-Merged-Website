from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from .models import (
    AchievementStat,
    Collaborator,
    DepartmentHighlight,
    DepartmentProfile,
    Laboratory,
    QuickLink,
    SiteSettings,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(ModelAdmin):
    fieldsets = (
        ('University & Department Identity', {
            'fields': ('university_name', 'department_name', 'tagline', 'university_logo', 'tech_raftaar_logo'),
        }),
        ('Opening Intro Video', {
            'fields': ('intro_enabled', 'intro_video'),
        }),
        ('Contact & Location', {
            'fields': ('top_email', 'top_phone', 'address', 'office_hours', 'maps_embed_url', 'maps_link_url'),
        }),
        ('Social & Footer', {
            'fields': ('twitter_url', 'linkedin_url', 'youtube_url', 'footer_text', 'footer_credits'),
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()


@admin.register(DepartmentProfile)
class DepartmentProfileAdmin(ModelAdmin):
    fieldsets = (
        ('Opening Animation Video', {
            'fields': ('opening_video', 'opening_video_enabled'),
            'description': 'Upload an MP4/WebM video to play when visitors open the homepage.',
        }),
        ('Homepage Hero Banner', {
            'fields': ('hero_image', 'hero_title', 'hero_subtitle'),
        }),
        ('About the Department', {
            'fields': ('about_summary', 'about_image'),
        }),
        ('Vision & Mission', {
            'fields': ('vision', 'mission'),
        }),
        ('Leadership Messages', {
            'fields': ('dean_message', 'hod_message'),
        }),
    )

    def has_add_permission(self, request):
        return not DepartmentProfile.objects.exists()


@admin.register(Laboratory)
class LaboratoryAdmin(ModelAdmin):
    list_display = ('preview', 'name', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('name', 'description')

    @admin.display(description='Image')
    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px;width:60px;object-fit:cover;border-radius:6px;" />', obj.image.url)
        return '—'


@admin.register(AchievementStat)
class AchievementStatAdmin(ModelAdmin):
    list_display = ('label', 'value', 'icon_name', 'display_order')
    list_editable = ('value', 'display_order')


@admin.register(DepartmentHighlight)
class DepartmentHighlightAdmin(ModelAdmin):
    list_display = ('title', 'link_url', 'display_order')
    list_editable = ('display_order',)


@admin.register(Collaborator)
class CollaboratorAdmin(ModelAdmin):
    list_display = ('preview', 'name', 'website_url', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('name',)

    @admin.display(description='Logo')
    def preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height:36px;max-width:80px;object-fit:contain;" />', obj.logo.url)
        return '—'


@admin.register(QuickLink)
class QuickLinkAdmin(ModelAdmin):
    list_display = ('label', 'url', 'display_order')
    list_editable = ('display_order',)
