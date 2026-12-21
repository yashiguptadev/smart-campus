# Smart Campus Resource Optimizer
**Live demo:** https://smart-campus-ivory-eight.vercel.app

A web app for booking campus labs, halls and equipment without clashes.

## Features
- Four roles: Student, Faculty, Administrator, Maintenance Staff
- Resource search and availability
- Booking and cancellation with conflict checks
- Admin approvals
- Issue reporting and maintenance tracking
- Notifications

## Tech stack
Flask, SQLAlchemy, Flask-Login, PostgreSQL (Neon), Vercel, Selenium

## Run locally
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python seed.py
python app.py
```
Open http://127.0.0.1:5000. Without `DATABASE_URL`, it uses a local SQLite file.

## Tests
With the app running, in a second terminal:
```
pip install -r tests\requirements-test.txt
python tests\run_campus_tests.py
```