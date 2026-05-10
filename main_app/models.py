from django.db import models

class Course(models.Model):
    title=models.CharField(max_length=150)


    def __str__(self):
        return self.title
class Student(models.Model):
    name=models.CharField(max_length=150)
    lastname=models.CharField(max_length=150)
    birth_year=models.IntegerField()
    address=models.TextField(max_length=200)
    age=models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE,related_name='students')
    def __str__(self):
        return self.name


