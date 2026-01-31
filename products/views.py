from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .serializers import ProductsSerializer
from.models import Product
from rest_framework import permissions
# Create your views here.


class ProductViewSet(ModelViewSet):
    serializer_class = ProductsSerializer
    queryset = Product
    permission_classes = [permissions.IsAuthenticated,]

