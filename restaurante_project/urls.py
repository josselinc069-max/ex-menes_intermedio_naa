from django.contrib import admin
from django.urls import path
from gestion.views import (
    lista_platos,
    estadisticas_pedidos,
    PedidoListView,
    PedidoDetailView,
    PedidoCreateView,
    PedidoUpdateView,
    PedidoDeleteView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('platos/', lista_platos, name='lista_platos'),
    
    # Rutas de la Segunda Práctica
    path('pedidos/estadisticas/', estadisticas_pedidos, name='estadisticas_pedidos'),
    path('pedidos/', PedidoListView.as_view(), name='pedido_list'),
    path('pedidos/<int:pk>/', PedidoDetailView.as_view(), name='pedido_detail'),
    path('pedidos/crear/', PedidoCreateView.as_view(), name='pedido_create'),
    path('pedidos/<int:pk>/editar/', PedidoUpdateView.as_view(), name='pedido_update'),
    path('pedidos/<int:pk>/eliminar/', PedidoDeleteView.as_view(), name='pedido_delete'),
]
