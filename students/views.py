from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Student, Achievement, Category
from .forms import StudentForm, AchievementForm

@login_required
def dashboard(request):
    total_students = Student.objects.count()
    active_students = Student.objects.filter(status='Active').count()
    total_achievements = Achievement.objects.count()
    pending_achievements = Achievement.objects.filter(status='Pending').count()
    
    context = {
        'total_students': total_students,
        'active_students': active_students,
        'total_achievements': total_achievements,
        'pending_achievements': pending_achievements,
    }
    return render(request, 'students/dashboard.html', context)

@login_required
def student_list(request):
    query = request.GET.get('q')
    students = Student.objects.all().order_by('name')

    if query:
        students = students.filter(
            Q(name__icontains=query) | 
            Q(register_number__icontains=query) | 
            Q(department__icontains=query)
        )

    return render(request, 'students/student_list.html', {'students': students, 'query': query})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    achievements = student.achievements.all().order_by('-date')
    return render(request, 'students/student_detail.html', {'student': student, 'achievements': achievements})

@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add New Student'})

@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/confirm_delete.html', {'object': student, 'type': 'Student'})

@login_required
def achievement_create(request):
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard') # Or wherever appropriate
    else:
        initial_student = request.GET.get('student_id')
        if initial_student:
             form = AchievementForm(initial={'student': initial_student})
        else:
             form = AchievementForm()
    return render(request, 'students/achievement_form.html', {'form': form, 'title': 'Add Achievement'})

@login_required
def achievement_update(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES, instance=achievement)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=achievement.student.pk)
    else:
        form = AchievementForm(instance=achievement)
    return render(request, 'students/achievement_form.html', {'form': form, 'title': 'Edit Achievement'})

@login_required
def achievement_delete(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    student_pk = achievement.student.pk
    if request.method == 'POST':
        achievement.delete()
        return redirect('student_detail', pk=student_pk)
    return render(request, 'students/confirm_delete.html', {'object': achievement, 'type': 'Achievement'})

@login_required
def approve_achievement(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    achievement.status = 'Approved'
    achievement.save()
    return redirect('student_detail', pk=achievement.student.pk)

@login_required
def reject_achievement(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    achievement.status = 'Rejected'
    achievement.save()
    return redirect('student_detail', pk=achievement.student.pk)

@login_required
def project_features(request):
    return render(request, 'students/features.html')
