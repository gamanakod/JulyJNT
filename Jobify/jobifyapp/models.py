from django.db import models

# Create your models here.
class User(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('job_seeker', 'Job Seeker'),
    )
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)
    email = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    role = models.CharField(max_length=20, 
                            choices=ROLE_CHOICES, default='job_seeker')


