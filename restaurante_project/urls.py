from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from gestion.views import (
    lista_platos,
    estadisticas_pedidos,
    PedidoListView,
    PedidoDetailView,
    PedidoCreateView,
    PedidoUpdateView,
    PedidoDeleteView,
    mesero_list,
    mesero_create,
    mesero_update,
    mesero_delete,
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

    # Rutas Examen Final - Pregunta 2: Vistas Web de Meseros
    path('meseros/', mesero_list, name='mesero_list'),
    path('meseros/nuevo/', mesero_create, name='mesero_create'),
    path('meseros/<int:pk>/editar/', mesero_update, name='mesero_update'),
    path('meseros/<int:pk>/eliminar/', mesero_delete, name='mesero_delete'),

    # Rutas Examen Final - Pregunta 4: Autenticación JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Rutas Examen Final - Preguntas 1 y 5: API REST
    path('api/', include('gestion.api_urls')),
]
