from django.shortcuts import render
from .models import PerfilEmpleado, RegistroAsistencia, RepartoPropina

def index(request):
    empleados = PerfilEmpleado.objects.all()
    asistencias = RegistroAsistencia.objects.all().order_by('-entrada')[:10]
    propinas = RepartoPropina.objects.all().order_by('-fecha')[:10]
    return render(request, 'personal/index.html', {
        'empleados': empleados,
        'asistencias': asistencias,
        'propinas': propinas
    })
