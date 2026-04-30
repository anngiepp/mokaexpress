from rest_framework import serializers
from .models import Postre, Categoria, Etiqueta  # CAMBIO


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


# NUEVO
class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = '__all__'


class PostreSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    # NUEVO
    etiquetas_detalle = EtiquetaSerializer(source='etiquetas', many=True, read_only=True)

    class Meta:
        model = Postre
        fields = '__all__'