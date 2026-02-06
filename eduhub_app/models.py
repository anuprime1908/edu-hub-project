from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    ROLE_CHOICES=[
        ('student','Student'),
        ('faculty','Faculty'),
    ]
    role = models.CharField(
        max_length=10,
        choices = ROLE_CHOICES,
        default= 'student'
    )

    def __str__(self):
        return f"{self.username} ({self.role})"

class ContentRecord(models.Model):
    title = models.CharField(max_length=200)
    course = models.CharField(max_length = 30)
    programme = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    content_pdf = models.FileField(upload_to='pdfs/%y/%m')

    #Foreign key relationship to the CustomUser model
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete= models.CASCADE,#makes sure that if the foreign key is deleted this record will be deleted as well
        limit_choices_to={'role':'faculty'} #integrity check : only teachers can upload pdf
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

