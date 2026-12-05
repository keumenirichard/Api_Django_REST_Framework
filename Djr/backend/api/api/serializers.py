from typing import NamedTuple

from api.models import Product
from rest_framework import serializers
class ProductSerializer1(serializers.ModelSerializer):
    email = serializers.EmailField(max_length = 100, write_only=True)
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['created_at','updated_at']

    def create(self, validated_data):
        email = validated_data.pop('email')
        print(email)
        return super().create(validated_data)



class ProductSerializer2(serializers.Serializer):
     name = serializers.CharField(max_length = 100)
     price = serializers.FloatField()
     description = serializers.CharField(max_length = 100)

     def create(self, validated_data):
         return Product.objects.create(**validated_data)



