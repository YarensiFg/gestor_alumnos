from django.urls import path
from .views import ejemplo_view, listas_view,eliminar_clase_view

app_name = "clases"

urlpatterns = [
    path("ejemplo/",ejemplo_view),
    path("lista/",listas_view, name="lista"),
    path("eliminar/",eliminar_clase_view, name="eliminar")
]
