from django.contrib import admin
from .models import Postre, Categoria, Etiqueta  # CAMBIO

admin.site.register(Categoria)

# NUEVO
admin.site.register(Etiqueta)

@admin.register(Postre)
class PostreAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria')

    # NUEVO
    filter_horizontal = ('etiquetas',)  # UI más cómoda para muchos a muchos