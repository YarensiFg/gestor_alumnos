from django.urls import path
from .views import ejemplo_view,lista_view,CrearMaestroView,eliminar_maestro_view,editar_maestro_view

app_name = "maestros"

urlpatterns = [
    path("ejemplo/",ejemplo_view),
    path("lista/",lista_view,name="lista"),
    path("agregar/",CrearMaestroView.as_view(),name="crear"),
    path("eliminar/",eliminar_maestro_view, name="eliminar"),
    path("editar/",editar_maestro_view, name="editar")
]
