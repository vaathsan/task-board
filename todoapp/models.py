from django.contrib.auth.models import User
from django.db import models

class Task(models.Model):
    CATEGORY_CHOICES = [
        ('today', 'Today'),
        ('week', 'This Week'),
        ('later', 'Later'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    title = models.CharField(max_length=255)
    is_done = models.BooleanField(default=False)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='today')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title