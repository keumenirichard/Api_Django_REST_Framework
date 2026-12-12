from api.models import Product
from .serializers import ProductSerializer1

from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer1
    queryset = Product.objects.all()

    #route pour les produits avec un prix superieur a 500
    @action(detail=False, methods=['GET'], url_path='expensive-products', url_name='expensive-products')
    def expensive_products(self, request, *args, **kwargs):
        products = Product.objects.filter(price__gte=500)
        context ={'request':request}
        serializer = ProductSerializer1(products, many=True, context=context)
        return Response(serializer.data, status = status.HTTP_200_OK)

    # pour avoir uniquement les produits de prix>500 lorsqu'on fait le get
    def get_queryset(self):
        return super().get_queryset().filter(price__gte=500)