
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Student
from .forms import StudentForm


def home(request):
    return render(request, 'students/home.html')


def dashboard(request):
    total_students = Student.objects.count()
    male_students = Student.objects.filter(gender='Male').count()
    female_students = Student.objects.filter(gender='Female').count()
    other_students = Student.objects.filter(gender='Other').count()

    return render(request, 'students/dashboard.html', {
        'total_students': total_students,
        'male_students': male_students,
        'female_students': female_students,
        'other_students': other_students,
    })


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students:list')
    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {'form': form})


def student_list(request):
    query = request.GET.get('q', '')
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(student_name__icontains=query) |
            Q(roll_number__icontains=query)
        )

    return render(request, 'students/student_list.html', {
        'students': students,
        'query': query
    })


def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('students:list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {'form': form})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()

    return redirect('students:list')


