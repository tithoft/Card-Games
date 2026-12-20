from django.shortcuts import render

def index(request):
    """The home page for Card Games."""
    return render(request, 'card_games/index.html')
