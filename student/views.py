from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student, Course
# Create your views here.
student_data = [
    {'name':'Deepak','age':19,'course':'MERN'},
    {'name':'Neymer','age':20,'course':'Python'},
    {'name':'Akhil','age':20,'course':'Flutter'},
]
def home(request):
    name='Bruclee'
    return render(request,'student/index.html',{'user':name})

def about(request):
    return render(request,'student/about.html')

def students(request):
    student_data = Student.objects.all()
    return render(request,'student/students.html',{'students':student_data})

def get_student(request,id):
    student = Student.objects.get(id=id)
    return render(request,'student/student.html',{'student':student})

def get_student_using_name(request,name):
    std = None
    for student in student_data:
        if student['name'] == name:
            std = student
    return render(request,'student/student.html',{'student':std})

def add_student(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        name = request.POST['name']
        age = int(request.POST['age'])
        course_id = request.POST['course']
        course = Course.objects.get(id=course_id)
        Student.objects.create(name=name,age=age,course=course)
        return redirect('students')
    return render(request,'student/add_student.html',{'courses':courses})

def delete_student(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('students')

def edit_student(request,id):
    courses = Course.objects.all()
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = int(request.POST['age'])
        student.course = Course.objects.get(id=request.POST['course'])
        student.save()
        return redirect('students')
    return render(request,'student/edit_student.html',{'student':student,'courses':courses,'is_logged_in':False})