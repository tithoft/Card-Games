from django.shortcuts import render, redirect
import random

def index(request):
    """The home page for Card Games."""
    request.session.pop('trick_cards', None)
    request.session.pop('trick_round', None)
    return render(request, 'card_games/index.html')

def card_guess(request):
    """Page for Card Guess Game."""

    # Start a new game
    if request.GET.get('new'):
        request.session.pop('trick_cards', None)
        request.session['trick_round'] = 0

    # Initialize the game
    if 'trick_cards' not in request.session:
        # Define card suits
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']

        # Define card ranks
        ranks = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']

        # Create a deck of 52 playing cards
        deck = []

        for suit in suits:
            for rank in ranks:
                filename = f"{rank}_of_{suit}".lower().replace(" ", "_")

                deck.append ({
                    'rank': rank,
                    'suit': suit,
                    'value': f'{rank} of {suit}',
                    'image': f'card_games/cards/{filename}.svg'
                })

        # Shuffle Deck
        random.shuffle(deck)

        request.session['trick_cards'] = deck[:21]
        request.session['trick_round'] = 0

    cards = request.session['trick_cards']
    round_number = request.session['trick_round']

    # Process User Column Choice
    if request.method == 'POST':
        chosen_column = int(request.POST.get('column'))

        # Deal 3 columns back into one deck and put selected column in middle
        stacks = [
            cards[0::3],
            cards[1::3],
            cards[2::3]
        ]

        selected_stack = stacks.pop(chosen_column)
        new_cards = stacks[0] + selected_stack + stacks[1]

        request.session['trick_cards'] = new_cards
        round_number += 1
        request.session['trick_round'] = round_number

        if round_number == 4:
            return redirect('card_games:trick_result')

        return redirect('card_games:card_guess')

    # Display cards in 3 columns
    stacks = [
        cards[0::3],
        cards[1::3],
        cards[2::3]
    ]

    return render(request, 'card_games/card_guess.html', {
        'stacks': stacks,
        'round_number': round_number + 1,
    })

def trick_result(request):
    cards = request.session.get('trick_cards')

    if not cards:
        return redirect('card_games:card_guess')

    selected_card = cards[10]

    return render(request, 'card_games/tricK_result.html', {
        'selected_card': selected_card,
    })