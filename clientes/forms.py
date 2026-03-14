from django import forms
from .models import Cliente

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
            
            
        
        
        
        
    #     fields = [
    #         'nombre',
    #         'documento',
    #         'telefono',
    #         'email',
    #         'observaciones'
    #         ]
        
    # widgets = {
    #     'nombre': forms.TextInput(attrs={'class': 'form-control'}),
    #     'documento': forms.TextInput(attrs={'class': 'form-control'}),
    #     'telefono': forms.TextInput(attrs={'class': 'form-control'}),
    #     'email': forms.EmailInput(attrs={'class': 'form-control'}),
    #     'observaciones': forms.Textarea(attrs={'class': 'form-control'}),
    # }