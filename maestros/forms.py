from .models import Maestro
from django.forms import ModelForm, DateInput

class MaestroForm(ModelForm):
    class Meta:
        model = Maestro
        fields = [
            "nombre","apellido_pat","apellido_mat","fecha_nacim","materia"
        ]
        widgets = {
            "fecha_nacim": DateInput(attrs={
                "type": "date",
            },format="%Y-%m-%d")
        }