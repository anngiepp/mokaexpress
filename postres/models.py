from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


# NUEVO
class Etiqueta(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Postre(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    creado = models.DateTimeField(auto_now_add=True)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='postres',
        null=True,
        blank=True
    )

    # NUEVO (muchos a muchos)
    etiquetas = models.ManyToManyField(
        Etiqueta,
        related_name='postres',
        blank=True  # IMPORTANTE: permite crear postres sin etiquetas
    )

    def __str__(self):
        return self.nombre