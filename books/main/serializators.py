from rest_framework import serializers
from .models import BookModel

class BookSerializer(serializers.Serializer):
    class Meta:
        model = BookModel
        fields = "__all__"

    def create(self, validated_data):
        return BookModel.objects.create(**validated_data)

