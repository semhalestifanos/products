from django.shortcuts import render
# View sets
from rest_framework import viewsets
from catalogue.models import Product
from .serializers import ProductSerializer
# Create your views here.
class ProductViewSet(viewsets.ModelViewSet):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer

