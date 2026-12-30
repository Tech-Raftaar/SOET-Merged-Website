from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import FacultyMember


def people_directory(request):
    query = request.GET.get('q', '').strip()
    specialization = request.GET.get('specialization', '').strip()

    dean = FacultyMember.objects.filter(is_active=True, role_type='dean').first()
    faculty_qs = FacultyMember.objects.filter(is_active=True).exclude(role_type='dean')
    if query:
        faculty_qs = faculty_qs.filter(
            Q(name__icontains=query) | Q(designation__icontains=query) | Q(specialization__icontains=query)
        )
    if specialization:
        faculty_qs = faculty_qs.filter(specialization__iexact=specialization)

    specializations = (
        FacultyMember.objects.filter(is_active=True)
        .exclude(specialization='')
        .values_list('specialization', flat=True)
        .distinct()
        .order_by('specialization')
    )

    return render(request, 'people/directory.html', {
        'active_nav': 'people',
        'dean': dean,
        'faculty_list': faculty_qs,
        'specializations': specializations,
        'query': query,
        'selected_specialization': specialization,
    })


def faculty_detail(request, slug):
    member = get_object_or_404(FacultyMember, slug=slug, is_active=True)
    return render(request, 'people/detail.html', {
        'active_nav': 'people',
        'member': member,
    })
