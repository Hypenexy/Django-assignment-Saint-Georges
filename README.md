# Ticket Management Backend

REST API for a custom ticket management system: tickets, sprints, backlog, token authentication and
role-based authorization (Admin / Employee).

**Stack**  
Python 3.11+  
Django 5.2 Django REST Framework  
PostgreSQL  
drf-spectacular (OpenAPI/Swagger)  

## 1. Installation

Make sure you run the commands appropriate for your OS
```bash
git clone https://github.com/Hypenexy/Django-assignment-Saint-Georges.git ticket_manager && cd ticket_manager
python -m venv .venv
# source .venv/bin/activate       # Linux/macOS
# .\.venv\Scripts\Activate.ps1    # Windows PowerShell (if blocked: Set-ExecutionPolicy -Scope Process Bypass)
python -m pip install -r requirements.txt
# cp .env.example .env            # Linux/macOS
# copy .env.example .env          # Windows
```
Then edit the .env with your postgres user, db and etc.
## 2. Database setup (PostgreSQL)

Either use a local server:

```bash
sudo -u postgres psql <<'SQL'
CREATE USER ticket_user WITH PASSWORD 'choose-a-password';
CREATE DATABASE ticket_manager OWNER ticket_user;
SQL
```

…or start one with Docker (reads the same `.env` values):

```bash
docker compose up -d db
```

Edit `.env`: set `DJANGO_SECRET_KEY` (generator command is in the file) and make `DB_*` match the database above.
`.env` is git-ignored; `.env.example` contains no real credentials.

## 3. Migrations

```bash
python manage.py migrate
python manage.py makemigrations --check --dry-run
```

## 4. Create users (Implemented soon)

```bash
python manage.py createsuperuser
python manage.py seed_demo
```

## 5. Run

```bash
python manage.py runserver
```