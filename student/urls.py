from django.urls import path
from . import views
urlpatterns = [
    path('',views.home),
    path('about/',views.about),
    path('students/',views.students,name='students'),
    path('students/add/',views.add_student,name='add_student'),
    path('students/<int:index>/',views.get_student),
    path('students/<str:name>/',views.get_student_using_name),
]

# contact
# students