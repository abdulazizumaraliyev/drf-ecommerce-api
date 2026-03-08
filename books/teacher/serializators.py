from rest_framework import serializers
from .models import TeacherModel


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherModel
        fields = '__all__'

    def validate_solary(self, value):
        if value<=0:
            return serializers.ValidationError('SALARY MAST BE GREATER THAN 0')
        return value