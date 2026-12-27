from django.urls import path
from . import api_views

urlpatterns = [
    
    path('meseros/mayores25/', api_views.meseros_mayores_25, name='api_meseros_mayores25'),
    path('platos/mayores50/', api_views.platos_mayores_50, name='api_platos_mayores50'),
    
    
    path('meseros/', api_views.crear_mesero_api, name='api_crear_mesero'),
    path('meseros/<int:pk>/', api_views.detalle_mesero_api, name='api_detalle_mesero'),
]
