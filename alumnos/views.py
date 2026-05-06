from django.shortcuts import render,redirect
from django.http.response import HttpResponse
from .models import Alumno
from datetime import datetime
from django.views.generic import FormView
from .forms import AlumnoForm
from django.urls import reverse_lazy

# Create your views here.

def ejemplo_view(request):
    print("camy")
    return HttpResponse("hola")

def lista_view(request):
    query = request.GET.get("query")
    if query:
        alumnos = Alumno.objects.filter(nombre__contains=query)
    else: 
        alumnos = Alumno.objects.all()
    contex ={
        "alumnos": alumnos
    }
    return render(request,"lista.html",contex)

class CrearAlumnoView(FormView):
    template_name = "crear_alumno.html"
    form_class = AlumnoForm
    success_url = reverse_lazy("lista")
    def form_valid(self, form:AlumnoForm):
        #nombre = form.cleaned_data["nombre"]
        #apellido_pat = form.cleaned_data["apellido_pat"]
        #apellido_mat = form.cleaned_data["apellido_mat"]
        #fecha_nacim = form.cleaned_data["fecha_nacim"]
        #generacion = form.cleaned_data["generacion"]
        #nuevo_alumno = Alumno.objects.create(
            #nombre=nombre,
            #apellido_pat=apellido_pat,
            #apellido_mat=apellido_mat,
            #fecha_nacim=fecha_nacim,
            #generacion=generacion)
        #nuevo_alumno.save()
        form.save()
        return super().form_valid(form)
    

def eliminar_alumno_view(request):
    if request.method == "POST":
        id_alumno = request.POST.get("id_alumno")
        alumno = Alumno.objects.get(id = id_alumno)
        alumno.delete()
    return redirect("lista")
    
def editar_alumno_view(request):
    if request.method == "POST":
        id_alumno = request.POST.get(
        "id_alumno")
        alumno = Alumno.objects.get(id = id_alumno)
        form = AlumnoForm(request.POST,instance=alumno)
        form.save()
    else:
        id_alumno = request.GET.get("id_alumno")
        alumno = Alumno.objects.get(id = id_alumno)
        form = AlumnoForm(instance=alumno)
        contex = {
            "id_alumno":id_alumno,
            "form":form
        }
        return render(request,"editar_alumno.html",contex)
    return redirect("lista")

