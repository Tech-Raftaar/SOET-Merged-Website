from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from .models import Committee, CommitteeMember, TeamAchievement, TeamProject


class CommitteeMemberInline(TabularInline):
    model = CommitteeMember
    extra = 2
    fields = ('name', 'role', 'designation', 'display_order')


class TeamProjectInline(TabularInline):
    model = TeamProject
    extra = 1
    fields = ('title', 'year', 'description', 'image', 'display_order')


class TeamAchievementInline(TabularInline):
    model = TeamAchievement
    extra = 1
    fields = ('title', 'year', 'description', 'display_order')


@admin.register(Committee)
class CommitteeAdmin(ModelAdmin):
    list_display = ('name', 'is_special_team', 'contact_email', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [CommitteeMemberInline, TeamProjectInline, TeamAchievementInline]
    fieldsets = (
        ('Committee / Team Info', {
            'fields': ('name', 'slug', 'is_special_team', 'display_order', 'is_active'),
        }),
        ('Purpose & Grievance Process', {
            'fields': ('purpose_and_responsibilities', 'grievance_process'),
        }),
        ('Contact Details', {
            'fields': ('contact_email', 'contact_phone'),
        }),
    )
