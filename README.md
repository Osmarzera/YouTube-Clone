# YouTube Clone

This project is a simple YouTube-inspired video platform built with Django.  
It allows users to register, log in, upload videos, browse content, and interact with likes and dislikes.

## What the project does

- User registration and authentication
- Login and logout flow
- Video listing page
- Video detail page
- Video upload with thumbnail support
- Basic like/dislike interaction
- Simple responsive UI for browsing and watching content
- Simple git Actions integration running basic tests when new code is pushed to main

## Technologies used

- Python
- Django
- SQLite
- ImageKit for media upload and storage
- python-dotenv for environment variables

## Requirements

- Python 3.10+
- pip
- Virtual environment

## Running locally:

Create a .env file inside the first (outer) youtube folder and add:
IMAGEKIT_PUBLIC_KEY=your_public_key
IMAGEKIT_PRIVATE_KEY=your_private_key
(You can get these keys from the ImageKit website by creating an account)

```on powershell in the cloned repository folder:

on powershell in the cloned repository folder:

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -e .

cd youtube

python manage.py migrate

python manage.py runserver

Open the app in your browser at:
http://127.0.0.1:8000/
```
