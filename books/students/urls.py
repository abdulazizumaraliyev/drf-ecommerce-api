from django.urls import path

from .views import StudentApi, StudentListCreateAPIView

urlpatterns = [
    path('update/', StudentApi.as_view()),
    path('salom/', StudentListCreateAPIView.as_view()),
]
