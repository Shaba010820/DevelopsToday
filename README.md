# Spy Cat Agency Backend

## Overview
CRUD приложение для управления шпионскими котами, миссиями и целями.

## Requirements
- Python 3.11+
- Django 5.x
- Django REST Framework
- SQLite (или любая другая БД)

## Installation
```bash
git clone <repo-url>
cd develops-today
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

P.S. Эндпоинты можете проверить в Postman (Base URL в postman: http://127.0.0.1:8000/api/)