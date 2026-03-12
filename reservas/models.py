from django.db import models
from clientes.models import Cliente
from habitaciones.models import Habitacion
from django.core.exceptions import ValidationError
from django.db.models import Q

class Reserva(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE)
    fecha_entrada = models.DateField()
    fecha_salida = models.DateField()
    personas = models.IntegerField()
    observaciones = models.TextField(blank=True)
    precio_total = models.DecimalField(max_digits=10, decimal_places=2)
    
    def clean(self):
        
        reservas_existentes = Reserva.objects.filter(
            habitacion=self.habitacion,
        ).filter(
            Q(fecha_entrada__lte=self.fecha_salida) & 
            Q(fecha_salida__gte=self.fecha_entrada)
        )
        
        if reservas_existentes.exists():
            raise ValidationError('La habitación ya está reservada para las fechas seleccionadas.')
    
    def __str__(self):
        return f'Reserva de {self.cliente} para {self.habitacion} del {self.fecha_entrada} al {self.fecha_salida}'
    
    

