from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = [
            'habitacion',
            'cliente',
            'fecha_entrada',
            'fecha_salida',
            'personas',
            'observaciones'
            ]
        
        widgets = {
            'habitacion': forms.Select(attrs={'class': 'form-control', 'class': 'form-control-lg small'}),
            'cliente': forms.Select(attrs={'class': 'form-control'}),
            'fecha_entrada': forms.DateInput(attrs={'type': 'date'}),
            'fecha_salida': forms.DateInput(attrs={'type': 'date'}),
            'personas': forms.NumberInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }