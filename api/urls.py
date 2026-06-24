from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ZonaViewSet, RegistroTraficoViewSet, MaterialViewSet

router = DefaultRouter()
router.register(r'zonas', ZonaViewSet)
router.register(r'trafico', RegistroTraficoViewSet)
router.register(r'materiales', MaterialViewSet)

urlpatterns = [
    path('', include(router.urls)),
]