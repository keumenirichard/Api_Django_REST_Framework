from api.models import Product
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view
from api.api.serializers import ProductSerializer1, ProductSerializer2
from rest_framework import status


# comment developper une api rest avec le decorateur api_view

@api_view(['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def product_api_view (request,pk=None, *args, **kwargs, ):


    if request.method == 'GET':
        if pk is not None:
            product = get_object_or_404(Product, pk=pk)
            context = {'request': request}
            serializer = ProductSerializer1(product, context=context)
            return Response(serializer.data, status=status.HTTP_200_OK)
        products = Product.objects.all()
        context={'request':request}
        serializer = ProductSerializer1(products, many=True, context=context)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        #on peut valider les données cotes api
        serializer = ProductSerializer2(data=request.data)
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