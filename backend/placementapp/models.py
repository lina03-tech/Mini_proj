from django.db import models
from userapp.models import User, StudentProfile
from django.utils import timezone

class PlacementPost(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    description = models.TextField()
    deadline = models.DateField()
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} at {self.company}"

class PlacementApplication(models.Model):
    placement = models.ForeignKey(PlacementPost, on_delete=models.CASCADE, related_name='applications')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    resume_url = models.URLField()  # You can use FileField if you're storing files
    applied_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.student.user.username} applied to {self.placement.title}"
