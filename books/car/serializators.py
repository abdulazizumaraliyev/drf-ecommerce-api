from .models import CarModel
from rest_framework import serializers

class CarSerializer(serializers.ModelSerializer):
    model = CarModel
    fields = ['brand', 'model', 'year']
    read_only_fields = ['year']
