from django.shortcuts import render,redirect
from django.http.response import HttpResponse
from .models import Clase

# Create your views here.
def ejemplo_view(request):
    return HttpResponse("clases")


def listas_view(request):
    clases = Clase.objects.all()
    contex ={
        "clases":clases
    }
    return render(request,"lista_clases.html",contex)

def eliminar_clase_view(request):
    if request.method == "POST":
        id_clase = request.POST.get("id_clase")
        clase = Clase.objects.get(id = id_clase)
        clase.delete()
    return redirect("clases:lista")
