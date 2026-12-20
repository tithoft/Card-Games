"""Defines URL patterns for card_games"""

from django.urls import path

from . import views

app_name = 'card_games'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
]
