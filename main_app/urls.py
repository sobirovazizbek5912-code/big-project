from django.urls import path
from .views import *

urlpatterns=[
    path('',index,name='index'),
    path('student/<int:id>/', student_detail, name='student_detail'),
    path('course/<int:id>/', course_students, name='course_students'),
    path('create/', create_student, name='create'),
]