from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from .models import AcademicDocument, Branch, Program


class BranchInline(TabularInline):
    model = Branch
    extra = 1


@admin.register(Program)
class ProgramAdmin(ModelAdmin):
    list_display = ('name', 'level', 'duration', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [BranchInline]


@admin.register(Branch)
class BranchAdmin(ModelAdmin):
    list_display = ('name', 'program', 'code', 'display_order')
    list_filter = ('program',)
    list_editable = ('display_order',)
    search_fields = ('name', 'code')


@admin.register(AcademicDocument)
class AcademicDocumentAdmin(ModelAdmin):
    list_display = ('title', 'doc_type', 'program', 'branch', 'semester', 'subject_code', 'uploaded_at')
    list_filter = ('doc_type', 'program', 'semester', 'branch')
    search_fields = ('title', 'subject_code', 'academic_year')
    fieldsets = (
        ('Document Classification', {
            'fields': ('doc_type', 'title', 'subject_code', 'academic_year'),
        }),
        ('Program & Semester Mapping', {
            'fields': ('program', 'branch', 'semester'),
            'description': 'Optional for department-wide Academic Calendars or Rules & Regulations.',
        }),
        ('File Upload', {
            'fields': ('file',),
        }),
    )
