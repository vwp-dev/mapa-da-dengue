from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.register),
    path('', views.map_page, name='map'),
    path('api/pontos/', views.api_spots, name='api_spots'),
]