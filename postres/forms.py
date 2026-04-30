from django import forms
from .models import Postre

class PostreForm(forms.ModelForm):
    class Meta:
        model = Postre
        fields = ['nombre', 'descripcion', 'precio', 'categoria']