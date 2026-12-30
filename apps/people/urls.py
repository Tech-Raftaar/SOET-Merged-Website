from django.urls import path

from . import views

app_name = 'people'

urlpatterns = [
    path('', views.people_directory, name='directory'),
    path('<slug:slug>/', views.faculty_detail, name='detail'),
]
