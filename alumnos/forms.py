from .models import Alumno
from django.forms import ModelForm, DateInput


class AlumnoForm(ModelForm):
    class Meta:
        model = Alumno
        fields = ["nombre","apellido_pat","apellido_mat","fecha_nacim","generacion"]
        widgets = {
            "fecha_nacim": DateInput(attrs={
                "type": "date",
            },format="%Y-%m-%d")
        }