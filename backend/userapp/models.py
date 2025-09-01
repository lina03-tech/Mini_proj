from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
# User
class User(AbstractUser):
    ROLE_CHOICES = [
        ('student','Student'),
        ('faculty','Faculty'),
        ('admin','Admin')
    ]
    role = models.CharField(max_length=10,choices=ROLE_CHOICES)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email','role']

    def __str__(self):
        return f"{self.username}({self.role})"
# end user

# student Profile
class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=50)
    batch = models.CharField(max_length=20)
    phone = models.CharField(max_length=12,blank=True)
    address = models.TextField(blank=True)

# end student profile

# faculty profile
class FacultyProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=50)
    designation = models.CharField(max_length=100)
    phone = models.CharField(max_length=12,blank=True)
    office_room = models.CharField(max_length=50,blank=True)

    

# end faculty profile