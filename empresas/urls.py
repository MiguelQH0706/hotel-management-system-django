from django.urls import path
from . import views

urlpatterns = [
    path('empresas/', views.lista_empresas, name='lista_empresas'),
    path('empresas/<int:empresa_id>/', views.detalle_empresa, name='detalle_empresa'),
    path('empresas/crear/', views.crear_empresa, name='crear_empresa'),
]
