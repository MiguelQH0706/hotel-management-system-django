from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    observaciones = models.TextField(blank=True)
    
    def __str__(self):
        return self.nombre
