from django.db import models
from django.utils import timezone       

# Create your models here.
class Alumno(models.Model):
    nombre = models.CharField()
    apellido_pat = models.CharField()
    apellido_mat = models.CharField()
    fecha_nacim =models.DateField()
    generacion = models.IntegerField()
    fecha_alta =models.DateTimeField(blank=True)
    matricula = models.CharField(blank=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido_pat} - {self.matricula}"

    def save(self,*args, **kwargs):
        ahora = timezone.now()
        self.fecha_alta = ahora
        init_nombre = self.nombre[0:2]
        init_nombre = "".join(init_nombre)
        init_appa = self.apellido_pat[0:2]
        init_appa = "".join(init_appa)
        init_apma =self.apellido_mat[0:2]
        init_apma ="".join(init_apma)
        fechastr = self.fecha_nacim.strftime("%d%m%y")
        matricula = f"{init_nombre}{init_appa}{init_apma}{fechastr}{self.generacion}"
        self.matricula = matricula.upper()
        super(Alumno,self).save(*args, **kwargs)