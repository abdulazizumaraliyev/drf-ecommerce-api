from django.urls import path
from .views import CarApiList
urlpatterns = [
    path('all/', CarApiList.as_view()),
]