from django.shortcuts import render
from rest_framework.generics import (ListCreateAPIView, 
                                     RetrieveUpdateDestroyAPIView)
from rest_framework.viewsets import ModelViewSet
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema

from .filters import CarFilter
from .models import Car
from .serializers import CarSerializer

class CustomPaginator(PageNumberPagination):
    page_size = 5
    page_query_param = "p"
    max_page_size = 5

# class CarsListApiView(ListCreateAPIView):
#     queryset = Car.objects.all()
#     serializer_class = CarSerializer


# class CarDetailApiView(RetrieveUpdateDestroyAPIView):
#     queryset = Car.objects.all()
#     serializer_class = CarSerializer
    
@extend_schema(tags=["Cars"], description='Avtomobillar ro‘yxatini ko‘rish, qo‘shish, tahrirlash va o‘chirish')    
class CarModelViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    pagination_class = CustomPaginator
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_class = CarFilter
    search_fields = ["model"]
    ordering_fields = ["price", "year"]