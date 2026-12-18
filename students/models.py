from django.db import models

class Student(models.Model):
    roll_number = models.CharField(max_length=20, unique=True)
    student_name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(
    max_length=10,
    choices=[
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
)
    department = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    marks = models.FloatField()

    def __str__(self):
        return self.student_name