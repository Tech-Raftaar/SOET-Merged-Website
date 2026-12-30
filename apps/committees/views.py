from django.shortcuts import render

from .models import Committee


def committees_list(request):
    committees = Committee.objects.filter(is_active=True).prefetch_related('members', 'projects', 'achievements')
    selected_slug = request.GET.get('committee', '').strip()

    active_committee = None
    if selected_slug:
        active_committee = committees.filter(slug=selected_slug).first()
    if not active_committee:
        active_committee = committees.first()

    return render(request, 'committees/index.html', {
        'active_nav': 'committees',
        'committees': committees,
        'active_committee': active_committee,
    })
