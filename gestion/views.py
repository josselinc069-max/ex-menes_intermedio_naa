from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django import forms
from .models import Plato, Pedido, Mesero
from .forms import MeseroForm

# Vista de la Primera Práctica (conservada)
def lista_platos(request):
    platos = Plato.objects.all()
    return render(request, 'gestion/lista_platos.html', {'platos': platos})

# a) Consultas mediante ORM (Vista basada en función)
def estadisticas_pedidos(request):
    # 1. Platos cuyo precio sea mayor a S/ 20, ordenados de mayor a menor precio
    platos_mayores_20 = Plato.objects.filter(precio__gt=20).order_by('-precio')
    
    # 2. Pedidos asociados a meseros de nacionalidad peruana
    pedidos_meseros_peruanos = Pedido.objects.filter(mesero__nacionalidad__icontains='peruan').order_by('-fecha', '-id')
    
    # 3. Cantidad total de pedidos registrados
    total_pedidos = Pedido.objects.count()
    
    # Segundo indicador para presentar dos tablas y dos indicadores
    total_platos_caros = platos_mayores_20.count()

    contexto = {
        'platos_mayores_20': platos_mayores_20,
        'pedidos_meseros_peruanos': pedidos_meseros_peruanos,
        'total_pedidos': total_pedidos,
        'total_platos_caros': total_platos_caros,
    }
    return render(request, 'gestion/estadisticas_pedidos.html', contexto)

# Formulario con estilos Bootstrap 5 para CreateView y UpdateView
class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['fecha', 'comensal', 'mesero', 'plato']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'comensal': forms.Select(attrs={'class': 'form-select'}),
            'mesero': forms.Select(attrs={'class': 'form-select'}),
            'plato': forms.Select(attrs={'class': 'form-select'}),
        }

# b) Listado mediante ListView
class PedidoListView(ListView):
    model = Pedido
    template_name = 'gestion/pedido_list.html'
    context_object_name = 'pedidos'
    ordering = ['-fecha', '-id']

# c) Detalle mediante DetailView
class PedidoDetailView(DetailView):
    model = Pedido
    template_name = 'gestion/pedido_detail.html'
    context_object_name = 'pedido'

# d) Registro mediante CreateView
class PedidoCreateView(CreateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'gestion/pedido_form.html'
    success_url = reverse_lazy('pedido_list')

# e) Actualización mediante UpdateView
class PedidoUpdateView(UpdateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'gestion/pedido_form.html'
    success_url = reverse_lazy('pedido_list')

# f) Eliminación mediante DeleteView
class PedidoDeleteView(DeleteView):
    model = Pedido
    template_name = 'gestion/pedido_confirm_delete.html'
    context_object_name = 'pedido'
    success_url = reverse_lazy('pedido_list')

# --- EXAMEN FINAL - PREGUNTA 2: Vistas Web para el modelo Mesero ---

def mesero_list(request):
    meseros = Mesero.objects.filter(nacionalidad__icontains='peruan').order_by('id')
    return render(request, 'gestion/mesero_list.html', {'meseros': meseros})

def mesero_create(request):
    if request.method == 'POST':
        form = MeseroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mesero_list')
    else:
        form = MeseroForm()
    return render(request, 'gestion/mesero_form.html', {
        'form': form,
        'titulo': 'Registrar Nuevo Mesero'
    })

def mesero_update(request, pk):
    mesero = get_object_or_404(Mesero, pk=pk)
    if request.method == 'POST':
        form = MeseroForm(request.POST, instance=mesero)
        if form.is_valid():
            form.save()
            return redirect('mesero_list')
    else:
        form = MeseroForm(instance=mesero)
    return render(request, 'gestion/mesero_form.html', {
        'form': form,
        'titulo': f'Actualizar Mesero: {mesero.nombre}'
    })

def mesero_delete(request, pk):
    mesero = get_object_or_404(Mesero, pk=pk)
    if request.method == 'POST':
        mesero.delete()
        return redirect('mesero_list')
    return render(request, 'gestion/mesero_confirm_delete.html', {'mesero': mesero})
