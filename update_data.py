import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edutrack_project.settings')
django.setup()

from students.models import Achievement, Category

# 1. Update Categories to be clear
categories_map = {
    'Technical': 'Technical Certifications and Workshops',
    'Academic': 'Academic Awards and Scholarships',
    'Sports': 'Athletics and Sports Achievements',
    'Cultural': 'Cultural and Extracurricular Activities'
}

for short_name, full_name in categories_map.items():
    Category.objects.get_or_create(name=short_name, defaults={'description': full_name})

# 2. Update existing Achievements with realistic data
titles = [
    "AWS Cloud Practitioner Certification",
    "National Level Hackathon - First Runner Up",
    "Dean's List for Academic Excellence",
    "Community Service Excellence Award",
    "Google Data Analytics Certificate",
    "Inter-University Research Symposium Winner",
    "Python Institute: Certified Associate",
    "Best Student Representative 2024"
]

descriptions = [
    "Successfully completed the AWS certification covering cloud concepts, security, and technology.",
    "Led a team of 4 to build a sustainable energy monitoring app using IoT and Django.",
    "Recognized for maintaining a CGPA above 9.5 throughout the academic year.",
    "Organized a successful blood donation camp and digital literacy drive for local schools.",
    "Mastered data cleaning, analysis, and visualization using R and Tableau.",
    "Presented a winning paper on the impact of Machine Learning in healthcare.",
    "Achieved professional certification in Python programming fundamentals.",
    "Elected as the department lead for demonstrating exceptional leadership and coordination."
]

achievements = Achievement.objects.all()
for i, achievement in enumerate(achievements):
    # Cycle through our realistic data
    achievement.title = titles[i % len(titles)]
    achievement.description = descriptions[i % len(descriptions)]
    achievement.status = 'Approved' # Make them look better by being approved
    achievement.save()

print(f"Successfully updated {achievements.count()} achievements with professional data.")
