from rest_framework import serializers
from .models import ProductModel


class ProductSerializer(serializers.ModelSerializer):

    def validate_price(self, value):
        if value<0:
            raise serializers.ValidationError('Price mast be plus')
        return value


    class Meta:
        model = ProductModel
        fields = '__all__'


    # def create(self, validated_data):
    #     return ProductModel.objects.create(**validated_data)
    #
    # def update(self, instance, validated_data):
    #     instance.name = validated_data.get('name', instance.name)
    #     instance.price = validated_data.get('price', instance.price)
    #     instance.save()
    #     return instance