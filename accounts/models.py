from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = (
        ("instructor", "Instructor"),
        ("student", "Student"),
    )

    role = models.CharField(
        max_length=20, choices=ROLE_CHOICES, default="student")

    REQUIRED_FIELDS = ["email", "role"]

    def __str__(self):
        return f"{self.username} ({self.role})"
