
# Care Plus – Hospital Management System

Care Plus is a hospital management web application built with Django to simplify everyday hospital operations — patient registration, appointment booking and doctor management — in one system.

## Features
- User registration and login (authentication)
- Appointment booking for patients
- Doctor and patient management
- Admin panel to manage doctors, patients and appointments

## Tech Stack
- **Backend:** Python, Django, Django ORM
- **Frontend:** HTML, CSS
- **Database:** SQL (SQLite/MySQL)

## Project Structure
Built using Django's MVT architecture with models for patients, doctors and appointments, connected using Django ORM relationships. Uses Django's admin interface for the admin panel.

## How to Run Locally
```bash
git clone https://github.com/lekha21-prog/Carepluss-Hospital-Management.git
cd Carepluss-Hospital-Management
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
