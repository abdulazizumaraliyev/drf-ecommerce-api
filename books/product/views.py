from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView, UpdateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import  Response
from rest_framework.views import APIView

from .models import ProductModel
from .serializators import ProductSerializer

# Create your views here.

class ProductCreate(ListCreateAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializer


class ProductUpdateApiView(UpdateAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializer


class ProductAll(RetrieveUpdateDestroyAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializer


class ProductAPIViw(APIView):
    def get(self, request):
        products = ProductModel.objects.all()
        return Response({'products':ProductSerializer(products, many=True).data})


    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'post': serializer.data})


    def put(self, request, *args, **kwargs):
        pk = kwargs.get('pk', None)
        if not pk:
            return Response({'error': 'method put is not allowed'})

        try:
            instance = ProductModel.objects.get(pk=pk)
        except:
            return Response({'error':'Object does not exists'})

        serializer = ProductSerializer(data=request.data, instance=instance)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'post': serializer.data})