from django.shortcuts import render, redirect
from .models import Book, Student, Course
from .forms import StudentForm, CourseModelForm

def home(request):
    return render(request, 'home.html')

def about(request):
    books = Book.objects.all()
    context = {"books": books}
    return render(request, "about.html", context)

def courses(request):
    courses = Course.objects.all()

    if request.method == "POST":
        form = CourseModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("courses")
    else:
        form = CourseModelForm()

    context = {
        "courses": courses,
        "form": form
    }
    return render(request, "courses.html", context)


def students(request):
    students = Student.objects.select_related("course").all()

    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            Student.objects.create(
                full_name=form.cleaned_data["full_name"],
                email=form.cleaned_data["email"],
                course=form.cleaned_data["course"]
            )
            return redirect("students")
    else:
        form = StudentForm()

    context = {
        "students": students,
        "form": form
    }
    return render(request, "students.html", context)