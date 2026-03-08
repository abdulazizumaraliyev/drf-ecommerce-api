from django.shortcuts import render
from rest_framework.generics import ListAPIView, CreateAPIView, ListCreateAPIView
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import StudentModel
from .serializators import StudentSerializer


class StudentListCreateAPIView(ListCreateAPIView):
    queryset = StudentModel.objects.all()
    serializer_class = StudentSerializer


class StudentApi(APIView):
    def put(self, request, *args, **kwargs):
        pk = kwargs.get('pk', None)
        if not pk:
            return Response({'error': 'Method put is not alloved'})

        try:
            instance = StudentModel.objects.get(pk=pk)
        except:
            return Response({'error': 'bu yacheykada malumot yok'})

        serializer = StudentSerializer(data=request.data, instance=instance)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'post': serializer.data})
