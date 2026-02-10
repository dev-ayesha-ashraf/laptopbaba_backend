from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    LaptopViewSet, PerformanceSpecsViewSet, DisplaySpecsViewSet,
    DesignSpecsViewSet, StorageSpecsViewSet, BatterySpecsViewSet,
    GeneralSpecsViewSet, LaptopImageViewSet, LaptopAffiliateViewSet
)


router = DefaultRouter()
router.register(r'laptops', LaptopViewSet, basename='laptop')

urlpatterns = [
    path('', include(router.urls)),
]
