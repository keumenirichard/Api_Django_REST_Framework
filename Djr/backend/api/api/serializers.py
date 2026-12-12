

from api.models import Product
from rest_framework import serializers
class ProductSerializer1(serializers.ModelSerializer):
    email = serializers.EmailField(max_length = 100, write_only=True)
    price_in_euros =serializers.SerializerMethodField(source='get_price_in_euros')
    description =serializers.SerializerMethodField(source='get_description')
    link = serializers.HyperlinkedIdentityField(view_name="api:product_api_view_detail", lookup_field='pk')
    def __str__(self):
        return self.email
    class Meta:
        model = Product
        fields = ['id','name','email', 'price_in_euros', 'description', 'link']
        #excludes =  ['created_at','updated_at']

    def get_price_in_euros(self,obj): # get_<field_name>
       return obj.get_price_in_euros()

    def get_description(self,obj):
       return obj.get_description()
        # validation cote serializer


    def get_detail_link(self,obj): return obj.get_absolute_url()
    #def validate_name(self, value):  # validate_<field_name>  clean_<field_name> pour les formulaires
    #    if value in ['richard', 'lagare', 'sanchez']:
        #    raise serializers.ValidationError('You are not allowed to use this name')
     #   return value


    def create(self, validated_data):
        email = validated_data.pop('email')
        print(email)
        return super().create(validated_data)

   # validation cote


class ProductSerializer2(serializers.Serializer):
     name = serializers.CharField(max_length = 100)
     price = serializers.FloatField()
     description = serializers.CharField(max_length = 100)

     def create(self, validated_data):
         return Product.objects.create(**validated_data)



