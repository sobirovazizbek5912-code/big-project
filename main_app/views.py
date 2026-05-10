from django.shortcuts import render,redirect
from .models import Course, Student
from .forms import StudentForm


def index(request):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        'courses': courses,
        'students': students,
    }

    return render(request, 'main_app/index.html', context)

def student_detail(request, id):
    student = Student.objects.get(id=id)

    context = {
        'student': student
    }

    return render(request, 'main_app/detail.html', context)

def course_students(request, id):
    course = Course.objects.get(id=id)

    students = Student.objects.filter(course=course)

    context = {
        'course': course,
        'students': students
    }

    return render(request, 'main_app/course_students.html', context)


def create_student(request):
    form = StudentForm()

    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')

    return render(request, 'create.html', {'form': form})