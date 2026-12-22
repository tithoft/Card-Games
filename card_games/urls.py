"""Defines URL patterns for card_games"""

from django.urls import path

from . import views

app_name = 'card_games'
urlpatterns = [
    # Home page, shows list of games
    path('', views.index, name='index'),
    # Card guess game
    path('card_guess/', views.card_guess, name='card_guess'),
    path('trick_result/', views.trick_result, name='trick_result'),
]
