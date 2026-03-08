from django.urls import path
from .views import ProductAPIViw, ProductCreate, ProductUpdateApiView, ProductAll


urlpatterns = [
    path('create/', ProductAPIViw.as_view()),
    path('all/', ProductCreate.as_view()),
    path('update/<int:pk>', ProductUpdateApiView.as_view()),
    path('product/<int:pk>', ProductAll.as_view()),
]