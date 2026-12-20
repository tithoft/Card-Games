from django.shortcuts import render

def index(request):
    """The home page for Card Games."""
    return render(request, 'card_games/index.html')

def card_guess(request):
    """Page for Card Guess Game."""
    return render(request, 'card_games/card_guess.html')
