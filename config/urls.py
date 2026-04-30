from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('postres/', include('postres.urls')),
    path('pedidos/', include('pedidos.urls')),  # NUEVO
    path('api/v1/', include('postres.api_urls')),
]