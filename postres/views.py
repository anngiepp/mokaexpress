from django.shortcuts import render, redirect, get_object_or_404
from .models import Postre, Categoria, Etiqueta  # CAMBIO
from .forms import PostreForm

# -------- VISTAS HTML --------
def lista_postres(request):
    postres = Postre.objects.all()
    return render(request, 'postres/lista.html', {'postres': postres})


def crear_postre(request):
    form = PostreForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_postres')
    return render(request, 'postres/form.html', {'form': form})


def editar_postre(request, id):
    postre = get_object_or_404(Postre, id=id)
    form = PostreForm(request.POST or None, instance=postre)
    if form.is_valid():
        form.save()
        return redirect('lista_postres')
    return render(request, 'postres/form.html', {'form': form})


def eliminar_postre(request, id):
    postre = get_object_or_404(Postre, id=id)
    postre.delete()
    return redirect('lista_postres')


# -------- API REST --------
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .serializers import PostreSerializer, CategoriaSerializer, EtiquetaSerializer  # CAMBIO


class PostreViewSet(viewsets.ModelViewSet):
    queryset = Postre.objects.all().order_by('id')
    serializer_class = PostreSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = super().get_queryset()
        categoria_id = self.request.query_params.get('categoria')

        if categoria_id:
            queryset = queryset.filter(categoria_id=categoria_id)

        return queryset


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all().order_by('id')
    serializer_class = CategoriaSerializer
    permission_classes = [AllowAny]


# NUEVO
class EtiquetaViewSet(viewsets.ModelViewSet):
    queryset = Etiqueta.objects.all().order_by('id')
    serializer_class = EtiquetaSerializer
    permission_classes = [AllowAny]