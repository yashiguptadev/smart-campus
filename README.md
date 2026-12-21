# Smart Campus Resource Optimizer

Flask + SQLAlchemy + MySQL (SQLite for quick tests). Step 1: setup and authentication.

## Run on Windows

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python seed.py
python app.py
```

Open http://localhost:5000

## Demo logins (from `seed.py`)

| Role | Email | Password |
|---|---|---|
| Student | student@muj.edu | Stu@123 |
| Faculty | faculty@muj.edu | Fac@123 |
| Administrator | admin@muj.edu | Admin@123 |
| Maintenance | maintenance@muj.edu | Maint@123 |

## Using MySQL

1. In MySQL: `CREATE DATABASE smart_campus CHARACTER SET utf8mb4;`
2. In `.env` set `DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/smart_campus`
3. Run `python seed.py` again.

## Files

- `app.py` app factory, `config.py` settings, `extensions.py` db/login/CSRF
- `models.py` the five tables (users, resources, bookings, issues, notifications)
- `auth.py` login, register, logout; `main.py` role dashboards; `utils.py` `@roles_required`
- `templates/`, `static/css/style.css`

Element IDs `email`, `password`, `login-button` and `dashboard` match the Selenium script in Lab 12.
