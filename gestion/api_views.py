from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Mesero, Plato
from .serializers import MeseroSerializer, PlatoSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def meseros_mayores_25(request):
    meseros = Mesero.objects.filter(edad__gt=25).order_by('edad')
    serializer = MeseroSerializer(meseros, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([AllowAny])
def platos_mayores_50(request):
    platos = Plato.objects.filter(precio__gte=50).order_by('-precio')
    serializer = PlatoSerializer(platos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def crear_mesero_api(request):
    serializer = MeseroSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def detalle_mesero_api(request, pk):
    mesero = get_object_or_404(Mesero, pk=pk)

    if request.method == 'GET':
        serializer = MeseroSerializer(mesero)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        serializer = MeseroSerializer(mesero, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        mesero.delete()
        return Response({'mensaje': 'Mesero eliminado'}, status=status.HTTP_204_NO_CONTENT)
