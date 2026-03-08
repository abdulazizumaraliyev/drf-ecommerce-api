from django.urls import path
from .views import TeacherApiView
urlpatterns = [
    path('all/', TeacherApiView.as_view()),
]