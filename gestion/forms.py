from django import forms
from .models import Mesero

class MeseroForm(forms.ModelForm):
    class Meta:
        model = Mesero
        fields = ['nombre', 'nacionalidad', 'edad']
        labels = {
            'nombre': 'Nombre completo',
            'nacionalidad': 'Nacionalidad',
            'edad': 'Edad',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Carlos Pérez'}),
            'nacionalidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Peruana'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control', 'min': 18}),
        }
