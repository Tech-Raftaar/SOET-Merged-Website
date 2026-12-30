from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from .models import FacultyMember


@admin.register(FacultyMember)
class FacultyMemberAdmin(ModelAdmin):
    list_display = ('avatar', 'name', 'role_type', 'designation', 'specialization', 'display_order', 'is_active')
    list_filter = ('role_type', 'specialization', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('name', 'designation', 'specialization', 'email')
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Profile', {
            'fields': ('name', 'slug', 'photo', 'role_type', 'designation', 'specialization', 'qualification'),
        }),
        ('Contact & Bio', {
            'fields': ('email', 'phone', 'linkedin_url', 'bio'),
        }),
        ('Display Settings', {
            'fields': ('display_order', 'is_active'),
        }),
    )

    @admin.display(description='Photo')
    def avatar(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="height:40px;width:40px;object-fit:cover;border-radius:9999px;" />',
                obj.photo.url,
            )
        return '—'
