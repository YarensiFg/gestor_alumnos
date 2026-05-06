from django.db import models
from django.utils import timezone


# Create your models here.

class Maestro(models.Model):
    nombre = models.CharField()
    apellido_pat = models.CharField()
    apellido_mat = models.CharField()
    fecha_nacim = models.DateField()
    fecha_alta = models.DateTimeField(blank=True)
    matricula = models.CharField(blank=True)
    materia = models.CharField(null = True)

    def __str__(self):
        return f"{self.nombre} {self.apellido_pat} - {self.materia}"

    def save(self,*args, **kwargs):
        ahora = timezone.now()
        self.fecha_alta = ahora
        init_nombre = self.nombre[0:2]
        init_nombre = "".join(init_nombre)
        init_appa = self.apellido_pat[0:2]
        init_appa = "".join(init_appa)
        init_apma =self.apellido_mat[0:2]
        init_apma ="".join(init_apma)
        fecha_alta_str = self.fecha_alta.strftime("%d%m%y")
        fechastr = self.fecha_nacim.strftime("%d%m%y")
        matricula = f"M{init_nombre}{init_appa}{init_apma}{fechastr}{fecha_alta_str}"
        self.matricula = matricula.upper()
        super(Maestro,self).save(*args, **kwargs)