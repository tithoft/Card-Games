from django.shortcuts import render
import random

def index(request):
    """The home page for Card Games."""
    return render(request, 'card_games/index.html')

def card_guess(request):
    """Page for Card Guess Game."""

    # Define card suits
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']

    # Define card ranks
    ranks = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']

    # Create a deck of 52 playing cards
    deck = []

    for suit in suits:
        for rank in ranks:
            filename = f"{rank}_of_{suit}".lower().replace(" ", "_")

            card = {
                'rank': rank,
                'suit': suit,
                'value': f'{rank} of {suit}',
                'image': f'card_games/cards/{filename}.svg'
            }

            deck.append(card)

    # Shuffle Deck
    random.shuffle(deck)

    # Select random card
    selected_card = random.choice(deck)

    context = {
        'deck': deck,
        'selected_card': selected_card,
        'deck_count': len(deck),
    }

    return render(request, 'card_games/card_guess.html', context)
