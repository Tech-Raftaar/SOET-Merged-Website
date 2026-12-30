from django.db.models import Q
from django.shortcuts import render

from apps.academics.models import AcademicDocument, Program
from apps.committees.models import Committee
from apps.news_events.models import Event, Notice
from apps.people.models import FacultyMember

from .models import (
    AchievementStat,
    Collaborator,
    DepartmentHighlight,
    DepartmentProfile,
    Laboratory,
    QuickLink,
)


def home(request):
    profile = DepartmentProfile.objects.first()
    dean = FacultyMember.objects.filter(is_active=True, role_type='dean').first()
    if not dean:
        dean = FacultyMember.objects.filter(is_active=True, role_type='hod').first()

    faculty_list = (
        FacultyMember.objects.filter(is_active=True)
        .exclude(role_type='dean')
        .order_by('display_order', 'name')
    )
    specializations = (
        faculty_list.exclude(specialization='')
        .values_list('specialization', flat=True)
        .distinct()
        .order_by('specialization')
    )

    labs = Laboratory.objects.filter(is_active=True)
    stats = AchievementStat.objects.all()
    programs = Program.objects.filter(is_active=True).prefetch_related('branches')

    documents = AcademicDocument.objects.select_related('program', 'branch').all()
    syllabus_docs = documents.filter(doc_type='syllabus')
    pyq_docs = documents.filter(doc_type='pyq')
    notes_docs = documents.filter(doc_type='notes')
    calendar_docs = documents.filter(doc_type='calendar')
    rules_docs = documents.filter(doc_type='rules')

    latest_notices = Notice.objects.filter(is_active=True)[:4]
    upcoming_events = Event.objects.filter(is_active=True, is_upcoming=True)[:2]
    past_events = Event.objects.filter(is_active=True, is_upcoming=False)[:3]
    if not upcoming_events.exists():
        upcoming_events = Event.objects.filter(is_active=True)[:2]

    committees = Committee.objects.filter(is_active=True).prefetch_related('members')
    highlights = DepartmentHighlight.objects.all()
    collaborators = Collaborator.objects.filter(is_active=True)
    quick_links = QuickLink.objects.all()

    return render(request, 'core/home.html', {
        'active_nav': 'home',
        'profile': profile,
        'dean': dean,
        'faculty_list': faculty_list,
        'specializations': specializations,
        'labs': labs,
        'stats': stats,
        'programs': programs,
        'documents': documents,
        'syllabus_docs': syllabus_docs,
        'pyq_docs': pyq_docs,
        'notes_docs': notes_docs,
        'calendar_docs': calendar_docs,
        'rules_docs': rules_docs,
        'latest_notices': latest_notices,
        'upcoming_events': upcoming_events,
        'past_events': past_events,
        'committees': committees,
        'highlights': highlights,
        'collaborators': collaborators,
        'quick_links': quick_links,
    })


def about(request):
    profile = DepartmentProfile.objects.first()
    labs = Laboratory.objects.filter(is_active=True)
    stats = AchievementStat.objects.all()
    dean = FacultyMember.objects.filter(is_active=True, role_type='dean').first()
    hod = FacultyMember.objects.filter(is_active=True, role_type='hod').first()

    return render(request, 'core/about.html', {
        'active_nav': 'about',
        'profile': profile,
        'labs': labs,
        'stats': stats,
        'dean': dean,
        'hod': hod,
    })


def contact(request):
    quick_links = QuickLink.objects.all()
    return render(request, 'core/contact.html', {
        'active_nav': 'contact',
        'quick_links': quick_links,
    })


def global_search(request):
    query = request.GET.get('q', '').strip()
    notices = Notice.objects.none()
    events = Event.objects.none()
    faculty = FacultyMember.objects.none()
    documents = AcademicDocument.objects.none()

    if query:
        notices = Notice.objects.filter(
            is_active=True
        ).filter(Q(title__icontains=query) | Q(summary__icontains=query))[:10]
        events = Event.objects.filter(
            is_active=True
        ).filter(Q(title__icontains=query) | Q(summary__icontains=query) | Q(venue__icontains=query))[:10]
        faculty = FacultyMember.objects.filter(
            is_active=True
        ).filter(Q(name__icontains=query) | Q(specialization__icontains=query) | Q(designation__icontains=query))[:10]
        documents = AcademicDocument.objects.filter(
            Q(title__icontains=query) | Q(subject_code__icontains=query)
        )[:10]

    return render(request, 'core/search.html', {
        'query': query,
        'notices': notices,
        'events': events,
        'faculty': faculty,
        'documents': documents,
    })
