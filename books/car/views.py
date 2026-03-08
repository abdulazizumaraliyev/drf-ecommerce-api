from rest_framework.generics import ListCreateAPIView
from .models import CarModel
from .serializators import CarSerializer


class CarApiList(ListCreateAPIView):
    queryset = CarModel.objects.all()
    serializer_class = CarSerializer