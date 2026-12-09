# InfoNest

InfoNest is a Django-based wiki and article publishing project. It provides user accounts and article workflows for creating, viewing, editing, deleting, and searching written content.

## Features

- Custom Django user model.
- User registration and authentication.
- Article listing and detail pages.
- Create, update, and delete article workflows with author/permission checks.
- Markdown rendering for article content.
- Article search.
- Django admin integration.

## Technology

- Python
- Django 4.2.11
- SQLite for the default development database
- django-crispy-forms and crispy-bootstrap5
- django-extensions
- Python-Markdown
- python-dotenv for environment-based configuration

## Project structure

~~~text
InfoNest/
├── .env.example
├── requirements.txt
└── wiki_site/
    ├── manage.py
    ├── accounts/       # Custom user model, forms, and account administration
    ├── articles/       # Article models, views, forms, and URLs
    ├── templates/
    └── wiki_site/      # Django project settings and URL configuration
~~~

## Requirements

- Python 3.9 or later
- pip

## Installation

~~~bash
git clone https://github.com/Martiannana/InfoNest.git
cd InfoNest

python -m venv .venv
~~~

Activate the virtual environment.

**Windows PowerShell**

~~~powershell
.venv\Scripts\Activate.ps1
~~~

**macOS / Linux**

~~~bash
source .venv/bin/activate
~~~

Install dependencies:

~~~bash
pip install -r requirements.txt
~~~

## Configure environment variables

Copy the example file to a local `.env` in the repository root:

~~~bash
cp .env.example .env
~~~

Generate a new Django secret key:

~~~bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
~~~

Set the generated value as `DJANGO_SECRET_KEY` in `.env`. The example file also includes `DJANGO_DEBUG` and `DJANGO_ALLOWED_HOSTS`. For local development, the example enables DEBUG and allows localhost. Do not commit your real `.env` file.

## Run locally

Run commands from the `wiki_site/` directory, where `manage.py` is located:

~~~bash
cd wiki_site
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
~~~

Open the local development URL printed by Django. The administration interface is available at `/admin/`.

## Before deployment

The settings now read the Django secret, debug flag, and allowed hosts from environment variables. For production, set DEBUG to false, configure the actual hostnames, use a strong unique secret, and review Django's deployment security checklist. Also configure HTTPS, static/media file serving, backups, and a production database as appropriate.
