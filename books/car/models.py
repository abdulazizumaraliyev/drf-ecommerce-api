from django.db import models

# Create your models here.
class CarModel(models.Model):
    brand = models.CharField()
    model = models.CharField()
    year = models.IntegerField()


    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"
