from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student, Course
from .forms import StudentForm
from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
    name='Bruclee'
    print(request.user.username)
    print(request.user.is_authenticated)
    return render(request,'student/index.html',{'user':name,'is_logged_in':request.user.is_authenticated})

def about(request):
    return render(request,'student/about.html')

def students(request):
    if request.user.is_authenticated:
        student_data = Student.objects.all()
        courses = Course.objects.all()
        course_id = request.GET.get('course',None)
        if course_id:
            course = Course.objects.get(id=course_id)
            student_data = Student.objects.filter(course=course)
        return render(request,'student/students.html',{'students':student_data,'courses':courses})
    else:
        return redirect('home')
    
@login_required
def get_student(request,id):
    student = Student.objects.get(id=id)
    return render(request,'student/student.html',{'student':student})

def get_student_using_name(request,name):
    std = None
    # for student in student_data:
    #     if student['name'] == name:
    #         std = student
    return render(request,'student/student.html',{'student':std})
@login_required
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('students')
    else:
        form = StudentForm()
    return render(request,'student/add_student.html',{'form':form})

@login_required
def delete_student(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('students')

@login_required
def edit_student(request,id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST,instance=student)
        if form.is_valid():
            form.save()
        return redirect('students')
    else:
        form = StudentForm(instance=student)
    return render(request,'student/edit_student.html',{'form':form})