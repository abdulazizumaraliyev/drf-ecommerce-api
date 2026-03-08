from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import BookModel
from .serializators import BookSerializer

# Create your views here.
class BookApi(APIView):
    def get(self, request):
        books = BookModel.objects.all()
        return Response({'posts':BookSerializer(books, many=True).data})


    def post(self, request):
        serializer = BookSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'post': serializer.data})