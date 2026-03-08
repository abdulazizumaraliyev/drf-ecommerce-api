from django.shortcuts import render
from .models import TeacherModel
from .serializators import TeacherSerializer
from rest_framework import generics

class TeacherApiView(generics.ListCreateAPIView):
    queryset = TeacherModel
    serializer_class = TeacherSerializer
    