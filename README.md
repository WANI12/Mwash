# Mwash

A Django-based replica scaffold for a water utility portal similar to mWater.

## Features
- Django project with MySQL configuration
- Authentication-based login/logout
- Dashboard with customer/location/water point stats
- Admin configuration for Customers, Locations, and Water Points

## Setup
1. Create a Python virtual environment:
   ```powershell
   python3.13.exe -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
<!-- 3. Configure MySQL environment variables:
   ```powershell
   $env:MYSQL_DATABASE = 'mwash'
   $env:MYSQL_USER = 'root'
   $env:MYSQL_PASSWORD = 'password'
   $env:MYSQL_HOST = '127.0.0.1'
   $env:MYSQL_PORT = '3306'
   $env:DJANGO_DEBUG = 'True'
   ``` -->
4. Run migrations:
   ```powershell
   python manage.py migrate
   ```
5. Create a superuser:
   ```powershell
   python manage.py createsuperuser
   ```
6. Start the server:
   ```powershell
   python manage.py runserver
   ```

## Notes
- The database settings are in `mwash/settings.py` and use environment variables for MySQL credentials.
- Use the admin interface at `/admin/` to add Customers, Locations, and Water Points.
- The dashboard is available at `/` after logging in.
