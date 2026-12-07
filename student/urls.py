from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about),
    path('students/',views.students,name='students'),
    path('students/add/',views.add_student,name='add_student'),
    path('students/<int:id>/',views.get_student,name='student'),
    path('students/<int:id>/delete',views.delete_student,name='delete_student'),
    path('students/<int:id>/edit',views.edit_student,name='edit_student'),
    path('students/<str:name>/',views.get_student_using_name),
]

# contact
# students