# socialGlot

A multilingual social language-exchange web application built with **Python** and **Django**.

## Overview

socialGlot connects language learners around the world to practice languages, share updates, and build community across cultures.

## Key Features

- **User Accounts & Profiles:** Registration, authentication, and customizable learner profiles.
- **Social Feed & Posts:** Create, view, and interact with community language-exchange posts.
- **Multilingual Focus:** Designed for learners connecting across multiple languages and regions.
- **Media Uploads:** Profile and post image handling with safe default fallbacks.

## Tech Stack

- **Backend:** Python · Django
- **Frontend:** HTML5 · CSS3 · Django Templates
- **Configuration & Packaging:** Poetry (`pyproject.toml`) · Environment-driven settings (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`)
- **Database:** SQLite (local development)

## Local Setup

1. Clone the repository and move into the project directory:
   ```bash
   git clone https://github.com/JalalBelsifar/socialglot-app
   cd socialglot-app
   ```
2. Create and activate a virtual environment, then install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Configure environment variables before running locally:
   ```bash
   export SECRET_KEY="your-local-secret-key"
   export DEBUG="True"
   export ALLOWED_HOSTS="localhost,127.0.0.1"
   ```
4. Apply database migrations and start the development server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
5. Open your local server address on port 8000 in your browser.
