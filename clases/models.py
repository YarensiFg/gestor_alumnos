from django.db import models
from maestros.models import Maestro
from alumnos.models import Alumno

# Create your models here.

class Clase(models.Model):
    maestro = models.ForeignKey(Maestro,on_delete=models.CASCADE)
    alumno = models.ForeignKey(Alumno,on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ("maestro","alumno")