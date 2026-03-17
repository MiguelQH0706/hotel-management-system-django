from django.db import models

class Empresa(models.Model):
    nombre = models.CharField(max_length=100)
    nit = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    
    rut_empresa = models.FileField(
        upload_to='ruts_empresas/',
        blank=True,
        null=True
    )
    def __str__(self):
        return self.nombre
