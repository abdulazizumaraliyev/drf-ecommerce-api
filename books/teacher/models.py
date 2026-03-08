from django.db import models



class TeacherModel(models.Model):
    name = models.CharField()
    subject = models.CharField()
    salary = models.IntegerField()