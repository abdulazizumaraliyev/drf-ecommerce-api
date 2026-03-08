from django.db import models

# Create your models here.

class StudentModel(models.Model):
    name = models.CharField()
    age = models.IntegerField()
    course = models.CharField()

