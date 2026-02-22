@echo off
echo ==========================================
echo Setting up CampusPulse Student Management System
echo ==========================================

echo Creating Virtual Environment...
python -m venv CampusPulse_env

echo Activating Environment and Installing dependencies...
call CampusPulse_env\Scripts\activate
pip install -r requirements.txt

echo.
echo Creating Database...
python create_db.py

echo.
echo Making Migrations...
python manage.py makemigrations students

echo.
echo Migrating Database...
python manage.py migrate

echo.
echo Seeding Data (Creating Admin and Mock Data)...
python manage.py seed_data

echo.
echo Setup Complete!
echo You can run the server using: python manage.py runserver
pause
