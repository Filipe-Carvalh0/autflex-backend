from django.contrib import admin
from .models import Product, ProductRawMaterial, RawMaterial

admin.site.register(Product)
admin.site.register(RawMaterial)
admin.site.register(ProductRawMaterial)