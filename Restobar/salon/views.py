from django.shortcuts import render, get_object_or_404
from .models import Mesa, Pedido
from carta.models import Producto, Categoria

def index(request):
    mesas = Mesa.objects.all().order_by('numero')
    
    # We could also gather open orders
    for mesa in mesas:
        mesa.pedido_activo = Pedido.objects.filter(mesa=mesa, estado='pendiente').first()

    context = {
        'mesas': mesas
    }
    return render(request, 'salon/mesas.html', context)

def pedido(request):
    return render(request, 'salon/pedido.html')

def crear_pedido(request):
    return render(request, 'salon/crear_pedido.html')

def agregar_item(request):
    return render(request, 'salon/agregar_item.html')

def reservas(request):
    return render(request, 'salon/reservas.html')

def menu_digital(request, token):
    mesa = get_object_or_404(Mesa, qr_token=token)
    categorias = Categoria.objects.all()
    productos = Producto.objects.filter(estado='activo')
    return render(request, 'salon/menu_digital.html', {
        'mesa': mesa,
        'categorias': categorias,
        'productos': productos
    })

