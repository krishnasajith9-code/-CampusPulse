import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edutrack_project.settings')
django.setup()

def export_schema():
    tables = ['students_student', 'students_category', 'students_achievement']
    with open('FULL_SQL_SCHEMA.sql', 'w') as f:
        f.write("-- CampusPulse Student Management System - Full SQL Schema
")
        f.write("-- Generated via Django Connection

")
        
        with connection.cursor() as cursor:
            for table in tables:
                cursor.execute(f"SHOW CREATE TABLE {table}")
                row = cursor.fetchone()
                f.write(f"-- Table structure for {table}
")
                f.write(row[1] + ";

")
    
    print("Success! Full schema saved to: FULL_SQL_SCHEMA.sql")

if __name__ == "__main__":
    export_schema()
