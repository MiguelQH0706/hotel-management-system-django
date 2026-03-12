from django.db import models
from clientes.models import Cliente

class Habitacion(models.Model):
    numero = models.CharField(max_length=10)
    tipo = models.CharField(max_length=50, blank=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    estado = models.CharField(max_length=20)
    especificaciones = models.TextField(blank=True)
    observaciones = models.TextField(blank=True)
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True)
    
    def __str__(self):
        return f'Habitación {self.numero}'
    
    
    
