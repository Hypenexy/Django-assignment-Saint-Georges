# Ticket Management Backend

REST API for a custom ticket management system: tickets, sprints, backlog, token authentication and
role-based authorization (Admin / Employee).

**Stack**  
Python 3.11+  
Django 5.2 Django REST Framework  
PostgreSQL  
drf-spectacular (OpenAPI/Swagger)  

## Sprint API

Sprint endpoints are under `/sprints/` and require a token in the
`Authorization: Token <key>` header. Authenticated admins and employees can list
and retrieve sprints; only admins can create, edit, or delete them. Admins close a
sprint with `POST /sprints/<id>/close/`. Sprint collections are paginated with
`page` and `page_size` query parameters.

Sprint fields include `name`, optional `description`, `start_date`, and
`end_date` (the end date cannot be earlier than the start date). The server sets
`created_by` and the initial `active` status. Closing is a separate operation,
and tickets cannot be newly assigned to a closed sprint. Deleting a sprint sets
its tickets' sprint to `null`, returning them to the backlog rather than
deleting them.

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


## 3. Migrations

```bash
python manage.py migrate
python manage.py makemigrations --check --dry-run
```

## 4. Create users

```bash
python manage.py createsuperuser
python manage.py seed_demo
```

## 5. Run

```bash
python manage.py runserver
```

### API overview

| URL | App |
|---|---|
| http://localhost:8000/api/docs/ | Swagger UI |
| http://localhost:8000/api/schema/ | OpenAPI schema |
| http://localhost:8000/admin/ | Django Admin |

**Using Django Admin** Create a superuser with the command above, you can create a user there or register on the POST endpoint
**Using Swagger UI** run `POST /accounts/login/`, copy the `token`, click **Authorize** and enter `Token <token>`
(the word `Token`, a space, then the value).


##### More of the API
- Register/login/logout: `/accounts/register/`, `/accounts/login/`, `/accounts/logout/`
- Tickets: `/tickets/`, `/tickets/create_ticket/`, `/tickets/modify_ticket/<id>/`
- Backlog: `/tickets/backlog/`
- Tickets by sprint: `/tickets/from_sprint/<sprint_id>/`
- Tickets assigned to a user: `/tickets/assigned_to/<user_id>/`
- Sprints: `/sprints/`


## 6. Tests

```bash
python manage.py test                      # needs the PostgreSQL user to have CREATEDB
DB_ENGINE=sqlite python manage.py test     # same suite without a PostgreSQL server (DJANGO_SECRET_KEY must still be set)
```