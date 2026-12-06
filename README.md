# Django Recipe Project

## Create Django Project
=> django-admin startproject <name of the project>

## Project Overview
A Django project with `home` and `account` apps, HTML templates, static assets, an SQLite database, and a recipe upload folder.

The visible templates are `about.html`, `base.html`, `index.html`, `login.html`, and `success.html`.

## Technologies
- Python
- Django
- SQLite
- HTML and CSS
- Django Templates and Django ORM

## Project Structure

```text
myproject/
├── account/
├── home/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── receipe/
│   └── receipe/
├── static/
│   └── 1.avif
├── templates/
│   ├── about.html
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── success.html
├── venv/
├── db.sqlite3
└── manage.py
```

## Features indicated by the project structure
- Separate `home` and `account` apps.
- Project-level and app-level URL routing.
- Shared and individual HTML templates.
- Static image asset at `static/1.avif`.
- SQLite database.
- Recipe upload folder at `receipe/receipe`.

The exact behavior of each page depends on the implementation in `views.py`, `urls.py`, models, and templates.

## Setup and Run (Windows)

Run commands from the folder containing `manage.py`.

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

Create an admin account if needed:

```bash
python manage.py createsuperuser
```

Admin URL: `http://127.0.0.1:8000/admin/`.

If the project has a `requirements.txt`, install dependencies using:

```bash
pip install -r requirements.txt
```

## Django Management Commands

| Command | Purpose |
|---|---|
| `python manage.py runserver` | Start the development server |
| `python manage.py runserver 8080` | Start on port 8080 |
| `python manage.py startapp appname` | Create a Django app |
| `python manage.py makemigrations` | Create migration files |
| `python manage.py migrate` | Apply migrations |
| `python manage.py showmigrations` | Show migration status |
| `python manage.py createsuperuser` | Create an admin user |
| `python manage.py changepassword username` | Change a user's password |
| `python manage.py check` | Check project configuration |
| `python manage.py shell` | Open Django Python shell |
| `python manage.py sqlmigrate appname 0001` | Display SQL for a migration |
| `python manage.py collectstatic` | Collect static files for deployment |

## Django Shell Commands

Start the shell:

```bash
python manage.py shell
```

### Import the recipe model
The earlier model example in this conversation was named `Receipe`. If it is defined in `home/models.py`, import it as follows:

```python
from home.models import Receipe
from myapp.models import Receipe
```

Use the actual app and class names from your `models.py` if they differ. Django model files are normally named `models.py`, not `model.py`.

### Read recipe records

```python
Receipe.objects.all()                 # All recipe objects
Receipe.objects.values()              # All records as dictionaries
Receipe.objects.count()               # Total record count
Receipe.objects.first()               # First record
Receipe.objects.last()                # Last record
Receipe.objects.filter(id=1)          # Filter by ID
Receipe.objects.get(id=1)             # Get exactly one record
Receipe.objects.order_by("-id")       # Newest IDs first
Receipe.objects.exists()              # Check whether any records exist
```

`get(id=1)` raises `DoesNotExist` if there is no matching record. Use `filter(id=1)` if you want an empty QuerySet instead.

### Read individual fields

```python
Receipe.objects.values_list("receipe_name", flat=True)
Receipe.objects.values_list("receipe_desc", flat=True)
Receipe.objects.values_list("receipe_image", flat=True)
```

### Print every recipe

```python
for item in Receipe.objects.all():
    print("ID:", item.id)
    print("Name:", item.receipe_name)
    print("Description:", item.receipe_desc)
    print("Image:", item.receipe_image)
    print("--------------------")
```

### Create, update, and delete

```python
# Create (adjust fields to match your model)
Receipe.objects.create(
    receipe_name="Veg Pulao",
    receipe_desc="Rice cooked with vegetables and spices"
)

# Update
item = Receipe.objects.get(id=1)
item.receipe_name = "Updated Recipe Name"
item.save()

# Delete one record
item = Receipe.objects.get(id=1)
item.delete()
```

If the image field is required, upload an image through your application or use the appropriate Django file-field API. Be careful: `Receipe.objects.all().delete()` deletes every recipe record.

### Django user/admin queries

```python
from django.contrib.auth.models import User

User.objects.all()
User.objects.filter(is_superuser=True)
User.objects.count()
```

Create a superuser from the terminal:

```bash
python manage.py createsuperuser
```

Change an existing user's password in the shell (only if that username exists):

```python
user = User.objects.get(username="admin")
user.set_password("Use-A-New-Strong-Password")
user.save()
```

Exit the shell:

```python
exit()
```

## Static Files and Media

For the static image `static/1.avif`:

```django
{% load static %}
<img src="{% static '1.avif' %}" alt="Project image">
```

The project tree shows a `receipe/receipe` upload folder. If the model uses `ImageField(upload_to="receipe")`, configure `MEDIA_ROOT` and `MEDIA_URL` in `settings.py` so uploaded images are stored and served from the intended media location. For example:

```python
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```

The correct settings and URL configuration should be checked against the actual project.

## Git and GitHub

```bash
git init
git status
git add .
git status
git commit -m "Initial Django recipe project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Replace the repository URL with your own. If `origin` already exists, check it with `git remote -v` instead of adding it again.

Generate a dependency file after installing the packages in your virtual environment:

```bash
pip freeze > requirements.txt
```

## GitHub and Security Notes
- Do not commit `venv/`, `db.sqlite3`, secrets, or `.env` files.
- Review uploaded images and files before publishing.
- Do not expose passwords or Django `SECRET_KEY`.
- The provided `.gitignore` excludes the `receipe/` upload folder. If you intentionally want to publish sample images, review and adjust that rule.


# Command	Purpose
python manage.py createsuperuser /	Create admin user
python manage.py changepassword admin /	Reset admin password
python manage.py shell /	Open Python shell
python manage.py runserver /	Start Django server

Import User model.
from django.contrib.auth.models import User

Find your admin user.
User.objects.filter(is_superuser=True)

Reset password.
user = User.objects.get(username='admin')
user.set_password('NewAdmin@123')
user.save()

Verify password.
user.check_password('NewAdmin@123')

Expected output:
True

Exit shell.
exit()

Find all superusers:
User.objects.filter(is_superuser=True).values(
    'id', 'username', 'email'
)



## Author
Bibhuti Bhusan Choudhury
