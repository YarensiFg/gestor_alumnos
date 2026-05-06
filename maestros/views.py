from django.shortcuts import render,redirect
from django.http.response import HttpResponse
from django.views.generic import FormView
from .forms import MaestroForm
from django.urls import reverse_lazy
from .models import Maestro
# Create your views here.


def ejemplo_view(request):
    return HttpResponse("Hola maestros")


class CrearMaestroView(FormView):
    template_name = "crear_maestro.html"
    form_class = MaestroForm
    success_url = reverse_lazy("maestros:lista")
    def form_valid(self, form:MaestroForm):
        form.save()
        return super().form_valid(form)
    


def lista_view(request):
    query = request.GET.get("query")
    if query:
        maestros = Maestro.objects.filter(nombre__contains = query)
    else:
        maestros = Maestro.objects.all()
    contex ={
        "maestros": maestros
    }
    return render(request,"lista_maestros.html",contex)


def eliminar_maestro_view(request):
    if request.method == "POST":
        id_maestro = request.POST.get("id_maestro")
        maestro = Maestro.objects.get(id = id_maestro)
        maestro.delete()
    return redirect("maestros:lista")


def editar_maestro_view(request):
    if request.method == "POST":
        id_maestro = request.POST.get("id_maestro")
        maestro = Maestro.objects.get(id =id_maestro)
        form = MaestroForm(request.POST,instance=maestro)
        form.save()
    else:
        id_maestro = request.GET.get("id_maestro")
        maestro = Maestro.objects.get(id = id_maestro)
        form = MaestroForm(instance=maestro)
        contex = {
            "id_maestro":id_maestro,
            "form":form
        }
        return render(request,"editar_maestro.html",contex)
    return redirect("maestros:lista")