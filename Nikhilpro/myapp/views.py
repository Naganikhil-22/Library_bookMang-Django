from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


# Display all students
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


# Add a new student
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        email = request.POST['email']

        Student.objects.create(
            name=name,
            age=age,
            course=course,
            email=email
        )

        return redirect('student_list')

    return render(request, 'add_student.html')


# Edit a student
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.email = request.POST['email']
        student.save()

        return redirect('student_list')

    return render(request, 'add_student.html', {'student': student})


# Delete a student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()

    return redirect('student_list')