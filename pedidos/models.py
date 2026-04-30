from django.db import models
from postres.models import Postre  # IMPORTANTE


class Pedido(models.Model):
    cliente = models.CharField(max_length=100)
    fecha = models.DateTimeField(auto_now_add=True)

    # muchos a muchos
    postres = models.ManyToManyField(Postre, related_name='pedidos')

    total = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    def calcular_total(self):
        self.total = sum(p.precio for p in self.postres.all())
        self.save()

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente}"