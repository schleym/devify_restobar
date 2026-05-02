from django.shortcuts import render
from .models import Pago, ComprobanteElectronico

def index(request):
    pagos = Pago.objects.all().order_by('-fecha')
    comprobantes = ComprobanteElectronico.objects.all().order_by('-fecha_emision')
    return render(request, 'cajas/index.html', {
        'pagos': pagos,
        'comprobantes': comprobantes
    })
