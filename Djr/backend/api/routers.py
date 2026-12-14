from django.urls import path
from api.api.viewsets import ProductViewSet
from rest_framework.routers import DefaultRouter, SimpleRouter


"""
default router est utilisé pour les opaerations crud
simple router est utilisé pour les seules opérations de lecture
"""

router = DefaultRouter()
router.register("v1/product/", ProductViewSet, basename="product"),


urlpatterns = router.urls