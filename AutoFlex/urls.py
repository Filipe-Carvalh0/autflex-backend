from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import (
    ProductViewSet, RawMaterialViewSet,
    ProductRawMaterialViewSet, ProductionSuggestionView
    )

router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'raw-materials', RawMaterialViewSet)
router.register(r'product-raw-materials', ProductRawMaterialViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path(
        'api/production/suggestion/', ProductionSuggestionView.as_view(),
        name='production-suggestion'
    )
]
