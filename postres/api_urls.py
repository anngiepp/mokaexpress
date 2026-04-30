from rest_framework.routers import DefaultRouter
from .views import PostreViewSet, CategoriaViewSet, EtiquetaViewSet  # CAMBIO

router = DefaultRouter()
router.register(r'postres', PostreViewSet)
router.register(r'categorias', CategoriaViewSet)

# NUEVO
router.register(r'etiquetas', EtiquetaViewSet)

urlpatterns = router.urls