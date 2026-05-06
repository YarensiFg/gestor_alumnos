from django.urls import path
from .views import ejemplo_view, lista_view,eliminar_alumno_view, editar_alumno_view ,CrearAlumnoView

urlpatterns = [
    path("ejemplo/",ejemplo_view),
    path("",lista_view, name="lista" ),
    path("agregar/",CrearAlumnoView.as_view(),name="agregar"),
    path("eliminar/",eliminar_alumno_view,name="eliminar"),
    path("editar/",editar_alumno_view,name="editar")
]
