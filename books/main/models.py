from django.db import models

# Create your models here.
class BookModel(models.Model):
    title = models.CharField()
    author = models.CharField(max_length=80)

