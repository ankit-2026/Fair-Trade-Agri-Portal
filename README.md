# Fair Trade Agri Portal (Django)

## Overview
This is a ready-to-run Django project scaffold for *Fair Trade Agri Portal* (SQLite). It includes:
- Custom user model with Farmer and Buyer roles
- Authentication (signup/login/logout)
- Farmer dashboard: add and view crops
- Buyer: browse crops & send offers
- Market rates page
- Admin integration for models
- Bootstrap templates and dynamic navbar

## Requirements
- Python 3.10+
- pip, virtualenv
- Install dependencies: `pip install -r requirements.txt`

## Setup
1. Create virtualenv and activate it:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # mac/linux:
   source venv/bin/activate
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Make migrations & migrate:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
4. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```
5. Run the dev server:
   ```bash
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000/

## Notes
- Ask me to add demo data; I can provide a script to populate sample users, crops, offers, and market rates.
- For production, set `DEBUG=False` and configure `SECRET_KEY`, allowed hosts, and a production-ready DB like PostgreSQL.
