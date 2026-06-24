from django.db import models  

# Catálogo de Zonas
class Zona(models.Model):
    id_zona = models.CharField(max_length=10, unique=True, verbose_name="ID de Zona")
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Pasillo/Área")
    
    def __str__(self):
        return f"{self.id_zona} - {self.nombre}"

# Métricas de Tráfico (Histórico)
class RegistroTrafico(models.Model):
    zona = models.ForeignKey(Zona, on_delete=models.CASCADE, related_name='registros')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Fecha y Hora")
    conteo = models.IntegerField(default=0, verbose_name="Conteo de Personas")

    def __str__(self):
        return f"Tráfico en {self.zona.id_zona} - {self.timestamp}"

# Catálogo de Productos/Materiales
class Material(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Producto/Material")
    zona = models.ForeignKey(Zona, on_delete=models.CASCADE, related_name='materiales')

    def __str__(self):
        return self.nombre