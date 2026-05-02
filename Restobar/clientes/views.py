from django.shortcuts import render
from .models import Cliente

def index(request):
    clientes = Cliente.objects.all().order_by('-puntos_acumulados')
    return render(request, 'clientes/index.html', {'clientes': clientes})
