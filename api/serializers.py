from rest_framework import serializers
from .models import Zona, RegistroTrafico, Material

class MaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Material
        fields = '__all__'

class RegistroTraficoSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegistroTrafico
        fields = '__all__'

class ZonaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Zona
        fields = '__all__'