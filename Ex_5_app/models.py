from django.db import models

class Book(models.Model):

    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)


class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Student(models.Model):
    full_name = models.CharField(max_length = 111)
    email = models.EmailField(max_length = 111)
    course = models.ForeignKey(Course, on_delete = models.CASCADE)