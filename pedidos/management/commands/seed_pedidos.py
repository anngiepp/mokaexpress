from django.core.management.base import BaseCommand
from pedidos.models import Pedido
from postres.models import Postre


class Command(BaseCommand):
    help = 'Carga pedidos de prueba'

    def handle(self, *args, **kwargs):

        postres = list(Postre.objects.all())

        if not postres:
            self.stdout.write("No hay postres")
            return

        pedido = Pedido.objects.create(cliente="Juan Perez")
        pedido.postres.set(postres[:2])
        pedido.calcular_total()

        self.stdout.write(self.style.SUCCESS('Pedidos creados'))