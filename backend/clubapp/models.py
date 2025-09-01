from django.db import models
from userapp.models import User  # Assuming this is your custom User model

class Announcement(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    target_group = models.CharField(max_length=100)  # Example: "All", "CS Dept" 
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
