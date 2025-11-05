
from django.shortcuts import render
from .models import Product
from .serializers import ProductSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics

class ProductApiView(APIView):
    def get(self, request):
        product = Product.objects.all()
        serializer = ProductSerializer(product, many=True)
        info = {
            'status' : 'Here is all projects from online shop',
            'shop' : serializer.data
        }
        return Response(info)

class ProductDetailView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'id'


class ProductCreateView(APIView):
    def post(self, request):
        datas = request.data
        serializer = ProductSerializer(data=datas)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status' : 'This product have added to your magazin',
                'info' : datas
            }
            return Response(info)

class ProductDeleteView(generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'id'

class ProductUpdateApiView(APIView):
    def put(self, request, id):
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response('Pls fill all fields to update this product')

    def patch(self, request, id):
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response('Smth have gone wrong')

class ProductMixedApiView(APIView):
    def get(self, request, id):
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product)
        info = {
            'status' : 'You can see describing of this product',
            'serializer' : serializer.data
        }
        return Response(info)

    def delete(self, request, id):
        try:
            book = Product.objects.get(id=id)
            book.delete()
            return Response({'status': 'This product deleted successfully'})
        except:
            return Response({'status': "There isn't product like that!"})

    def put(self, request, id):
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response('Pls fill all fields to update this product')

    def patch(self, request, id):
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response('Smth have gone wrong')