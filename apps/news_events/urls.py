from django.urls import path

from . import views

app_name = 'news_events'

urlpatterns = [
    path('events/', views.events_list, name='events_list'),
    path('events/<slug:slug>/', views.event_detail, name='event_detail'),
    path('notices/', views.notices_list, name='notices_list'),
]
