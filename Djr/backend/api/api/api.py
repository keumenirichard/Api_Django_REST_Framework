from api.models import Product
from rest_framework.response import Response
from rest_framework.decorators import api_view
from api.api.serializers import ProductSerializer1, ProductSerializer2
from rest_framework import status


# comment developper une api rest avec le decorateur api_view

@api_view(['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def product_api_view (request,pk=None, *args,**kwargs, ):


    if request.method == 'GET':
        if pk is not None:
            product = Product.objects.get(pk=pk)
            serializer = ProductSerializer2(product)
            return Response(serializer.data, status=status.HTTP_200_OK)
        products = Product.objects.all()
        serializer = ProductSerializer2(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        serializer = ProductSerializer1(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'PUT':
       if pk is None :
           return Response({'error': 'Please provide a valid product id'}, status=status.HTTP_400_BAD_REQUEST)
       product = Product.objects.get(pk=pk)
       serializer = ProductSerializer1(product, data=request.data)
       if serializer.is_valid(raise_exception=True):
           serializer.save()
           return Response(serializer.data, status=status.HTTP_201_CREATED)
       return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        if pk is None :
            return Response({'error': 'Please provide a valid product id'}, status=status.HTTP_400_BAD_REQUEST)
        product = Product.objects.get(pk=pk)
        product.delete()
        return Response({'message': 'Product deleted successfully'}, status=status.HTTP_200_OK)

    if request.method == 'PATCH':
        if pk is None :
            return Response({'error': 'Please provide a valid product id'}, status=status.HTTP_400_BAD_REQUEST)
        product = Product.objects.get(pk=pk)
        serializer = ProductSerializer1(product, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)