from django.urls import path
from .views import lista_postres, crear_postre, editar_postre, eliminar_postre

urlpatterns = [
    path('', lista_postres, name='lista_postres'),
    path('crear/', crear_postre, name='crear_postre'),
    path('editar/<int:id>/', editar_postre, name='editar_postre'),
    path('eliminar/<int:id>/', eliminar_postre, name='eliminar_postre'),
]