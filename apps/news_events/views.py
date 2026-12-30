from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Event, Notice


def events_list(request):
    category = request.GET.get('category', '').strip()
    upcoming_events = Event.objects.filter(is_active=True, is_upcoming=True)
    past_events = Event.objects.filter(is_active=True, is_upcoming=False)
    if category:
        past_events = past_events.filter(category=category)

    return render(request, 'news_events/events_list.html', {
        'active_nav': 'events',
        'upcoming_events': upcoming_events,
        'past_events': past_events,
        'selected_category': category,
        'categories': Event.CATEGORY_CHOICES,
    })


def event_detail(request, slug):
    event = get_object_or_404(Event.objects.prefetch_related('images'), slug=slug, is_active=True)
    return render(request, 'news_events/event_detail.html', {
        'active_nav': 'events',
        'event': event,
    })


def notices_list(request):
    category = request.GET.get('category', '').strip()
    query = request.GET.get('q', '').strip()

    notices_qs = Notice.objects.filter(is_active=True)
    if category:
        notices_qs = notices_qs.filter(category=category)
    if query:
        notices_qs = notices_qs.filter(Q(title__icontains=query) | Q(summary__icontains=query))

    paginator = Paginator(notices_qs, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'news_events/notices_list.html', {
        'active_nav': 'notices',
        'page_obj': page_obj,
        'selected_category': category,
        'query': query,
        'categories': Notice.CATEGORY_CHOICES,
    })
