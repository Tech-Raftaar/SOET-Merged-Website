from django.urls import path

from . import views

app_name = 'committees'

urlpatterns = [
    path('', views.committees_list, name='index'),
]
