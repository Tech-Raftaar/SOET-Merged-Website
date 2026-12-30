from django.db.models import Q
from django.shortcuts import render

from .models import AcademicDocument, Branch, Program


def academics_home(request):
    programs = Program.objects.filter(is_active=True).prefetch_related('branches')
    branches = Branch.objects.select_related('program').all()

    selected_program = request.GET.get('program', '')
    selected_branch = request.GET.get('branch', '')
    selected_semester = request.GET.get('semester', '')
    query = request.GET.get('q', '').strip()
    active_section = request.GET.get('section', 'programs')

    docs_qs = AcademicDocument.objects.select_related('program', 'branch').all()
    if selected_program:
        docs_qs = docs_qs.filter(program__slug=selected_program)
    if selected_branch:
        docs_qs = docs_qs.filter(branch_id=selected_branch)
    if selected_semester:
        docs_qs = docs_qs.filter(semester=selected_semester)
    if query:
        docs_qs = docs_qs.filter(Q(title__icontains=query) | Q(subject_code__icontains=query))

    syllabus_docs = docs_qs.filter(doc_type='syllabus')
    pyq_docs = docs_qs.filter(doc_type='pyq')
    notes_docs = docs_qs.filter(doc_type='notes')
    calendar_docs = AcademicDocument.objects.filter(doc_type='calendar')
    rules_docs = AcademicDocument.objects.filter(doc_type='rules')

    return render(request, 'academics/index.html', {
        'active_nav': 'academics',
        'programs': programs,
        'branches': branches,
        'semesters': range(1, 9),
        'selected_program': selected_program,
        'selected_branch': selected_branch,
        'selected_semester': selected_semester,
        'query': query,
        'active_section': active_section,
        'syllabus_docs': syllabus_docs,
        'pyq_docs': pyq_docs,
        'notes_docs': notes_docs,
        'calendar_docs': calendar_docs,
        'rules_docs': rules_docs,
    })
