from rest_framework import viewsets
from .models import Zona, RegistroTrafico, Material
from .serializers import ZonaSerializer, RegistroTraficoSerializer, MaterialSerializer

class ZonaViewSet(viewsets.ModelViewSet):
    queryset = Zona.objects.all()
    serializer_class = ZonaSerializer

class RegistroTraficoViewSet(viewsets.ModelViewSet):
    queryset = RegistroTrafico.objects.all()
    serializer_class = RegistroTraficoSerializer

class MaterialViewSet(viewsets.ModelViewSet):
    queryset = Material.objects.all()
    serializer_class = MaterialSerializer