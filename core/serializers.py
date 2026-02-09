from rest_framework import serializers
from .models import Product, RawMaterial, ProductRawMaterial

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class RawMaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = RawMaterial
        fields = '__all__'


class ProductRawMaterialSerializer(serializers.ModelSerializer):
    
    raw_material_name = serializers.CharField(source='raw_material.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = ProductRawMaterial
        fields = ['id', 'product', 'raw_material', 'quantity_required', 'raw_material_name', 'product_name']
