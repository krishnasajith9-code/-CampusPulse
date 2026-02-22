from django.core.management.base import BaseCommand
from students.models import Student, Achievement, Category
from django.contrib.auth.models import User
from faker import Faker
import random
from datetime import datetime

class Command(BaseCommand):
    help = 'Seeds the database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Clear existing data
        Achievement.objects.all().delete()
        Student.objects.all().delete()
        Category.objects.all().delete()
        User.objects.filter(username='admin').delete()

        # Create Categories
        categories = ['Sports', 'Academic', 'Cultural', 'Technical', 'Social Service']
        category_objects = []
        for cat in categories:
            c = Category.objects.create(name=cat, description=f'{cat} achievements')
            category_objects.append(c)

        # Create Superuser
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')
        self.stdout.write('Superuser "admin" created.')

        # Kerala Names Data
        first_names = [
            'Rahul', 'Anjali', 'Arjun', 'Sneha', 'Adithya', 'Meera', 'Pranav', 'Lakshmi',
            'Siddharth', 'Parvathy', 'Vishnu', 'Kavya', 'Gokul', 'Devika', 'Abhijith', 'Nandana',
            'Harish', 'Gayathri', 'Nikhil', 'Malavika', 'Akshay', 'Keerthi', 'Ashwin', 'Sandra',
            'Rohan', 'Ammu', 'Sooraj', 'Anjana', 'Kiran', 'Deepika'
        ]
        last_names = [
            'Nair', 'Menon', 'Pillai', 'Warrier', 'Nambiar', 'Iyer', 'Kurian', 'Thomas',
            'Joseph', 'Mathew', 'Varghese', 'George', 'Panicker', 'Moopan', 'Shenoy',
            'Dev', 'Raj', 'Kumar', 'Prasad', 'Chandran'
        ]

        courses = [
            "B.Tech Computer Science", "B.Tech IT", "B.Sc Data Science", 
            "M.Sc Data Science", "B.Tech AI & ML", "B.Sc Statistics"
        ]
        departments = [
            "Computer Science", "Information Technology", "Statistics", 
            "Data Science", "Mathematics"
        ]

        fake = Faker('en_IN')

        # Create 30 Students
        for i in range(30):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            full_name = f"{first_name} {last_name}"
            
            student = Student.objects.create(
                name=full_name,
                email=f"{first_name.lower()}.{last_name.lower()}@example.com",
                register_number=f"REG{2024000 + i}",
                course=random.choice(courses),
                batch="2024-2028",
                department=random.choice(departments),
                status=random.choice(['Active', 'Active', 'Active', 'Inactive']),
            )

            # Create 2 Achievements for each student
            for _ in range(2):
                Achievement.objects.create(
                    student=student,
                    title=fake.sentence(nb_words=4),
                    description=fake.paragraph(nb_sentences=2),
                    category=random.choice(category_objects),
                    date=fake.date_between(start_date='-1y', end_date='today'),
                    status=random.choice(['Pending', 'Approved', 'Rejected'])
                )

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with 30 students and achievements.'))
