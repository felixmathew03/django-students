from django.shortcuts import render,redirect
from django.http import HttpResponse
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
    return render(request,'student/students.html',{'students':student_data})

def get_student(request,index):
    return HttpResponse(f'Name of student : {student_data[index]['name']}')

def get_student_using_name(request,name):
    std = None
    for student in student_data:
        if student['name'] == name:
            std = student
    return render(request,'student/student.html',{'student':std})

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = int(request.POST['age'])
        course = request.POST['course']
        student_data.append({'name':name,'age':age,'course':course})
        return redirect('students')
    return render(request,'student/add_student.html')