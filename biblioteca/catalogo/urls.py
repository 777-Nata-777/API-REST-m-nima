from django.urls import path
from .views import LibroList, LibroDetail

urlpatterns = [
    path('api/libros/', LibroList.as_view()),
    path('api/libros/<int:pk>/', LibroDetail.as_view()),
]
