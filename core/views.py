from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from core.services.production_service import calculate_production_suggestion
from .models import Product, RawMaterial, ProductRawMaterial
from .serializers import (
    ProductSerializer,
    RawMaterialSerializer,
    ProductRawMaterialSerializer
)

class ProductionSuggestionView(APIView):
    #Returns the suggested production based on available raw materials
    def get(self, request):
        result = calculate_production_suggestion()
        return Response(result, status=status.HTTP_200_OK)

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class RawMaterialViewSet(ModelViewSet):
    queryset = RawMaterial.objects.all()
    serializer_class = RawMaterialSerializer


class ProductRawMaterialViewSet(ModelViewSet):
    queryset = ProductRawMaterial.objects.all()
    serializer_class = ProductRawMaterialSerializer