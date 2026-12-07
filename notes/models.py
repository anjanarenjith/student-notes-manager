
from django.db import models
from django.contrib.auth.models import User


class Note(models.Model):

    SUBJECT_CHOICES = [
        ('Python', 'Python'),
        ('Database', 'Database'),
        ('Web', 'Web'),
        ('Maths', 'Maths'),
        ('Other', 'Other'),
    ]

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=100)

    subject = models.CharField(
        max_length=20,
        choices=SUBJECT_CHOICES
    )

    content = models.TextField()

    is_important = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
