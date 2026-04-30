from django.core.management.base import BaseCommand
from postres.models import Categoria, Postre, Etiqueta


class Command(BaseCommand):
    help = 'Carga datos iniciales'

    def handle(self, *args, **kwargs):

        # CATEGORIAS
        tortas, _ = Categoria.objects.get_or_create(nombre="Tortas")
        helados, _ = Categoria.objects.get_or_create(nombre="Helados")

        # ETIQUETAS
        vegano, _ = Etiqueta.objects.get_or_create(nombre="Vegano")
        sin_azucar, _ = Etiqueta.objects.get_or_create(nombre="Sin Azucar")

        # POSTRES
        p1, _ = Postre.objects.get_or_create(
            nombre="Torta de Chocolate",
            defaults={
                "descripcion": "Clásica",
                "precio": 15.00,
                "categoria": tortas
            }
        )

        p2, _ = Postre.objects.get_or_create(
            nombre="Helado de Vainilla",
            defaults={
                "descripcion": "Cremoso",
                "precio": 8.00,
                "categoria": helados
            }
        )

        # RELACIONES
        p1.etiquetas.set([vegano])
        p2.etiquetas.set([sin_azucar])

        self.stdout.write(self.style.SUCCESS('Datos cargados correctamente'))