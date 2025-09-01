from django.db import models
from userapp.models import User

class StudyMaterial(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'faculty'})
    file = models.FileField(upload_to='study_materials/')
    subject = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    semester = models.CharField(max_length=20)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
