from django.db import models
from empresas.models import Empresa

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    observaciones = models.TextField(blank=True)
    empresa = models.ForeignKey(
        Empresa,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    rut_facturacion = models.FileField(
        upload_to='ruts_clientes/',
        blank=True,
        null=True
    )
    
    def __str__(self):
        return self.nombre
