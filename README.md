# Card Tricks & Games

## Overview

Card Tricks & Games is a Django web application built with Python, HTML, and Tailwind CSS. It provides an interactive collection of card games and magic tricks.

The first game is the classic 21 Card Magic Trick, where players select a card, identify its stack, and watch the application reveal their chosen card.

## Features

- Interactive 21 Card Magic Trick.
- Three columns of face-down playing cards.
- Multiple rounds of stack selection.
- Automatic card shuffling and dealing.
- Card reveal at the end of the trick.
- Responsive design using Tailwind CSS.

## Technologies Used

- Python
- Django
- HTML5
- Tailwind CSS

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Card-Games
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Django

```bash
pip install django
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open your browser at:

http://127.0.0.1:8000/

## Project Structure

```text
Card-Games/
├── card_games/
│   ├── migrations/
│   ├── static/
│   │   └── card_games/
│   │       └── cards/
│   ├── templates/
│   │   └── card_games/
│   │       ├── base.html
│   │       ├── index.html
│   │       ├── card_guess.html
│   │       └── trick_result.html
│   ├── urls.py
│   └── views.py
├── card_games_project/
│   ├── settings.py
│   └── urls.py
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Future Improvements

- Add more card tricks and games.
- Improve card animations.
- Add sound effects.
- Introduce player scores.
- Improve the overall user experience.

## Author

Developed as a personal Django learning project.