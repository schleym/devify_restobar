from django.db import models
from django.contrib.auth.models import User

class PerfilEmpleado(models.Model):
    ROLES = (
        ('admin', 'Administrador'),
        ('mesero', 'Mesero'),
        ('cocinero', 'Cocinero'),
        ('barman', 'Barman'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    rol = models.CharField(max_length=20, choices=ROLES, default='mesero')
    telefono = models.CharField(max_length=20, blank=True, null=True)
    sueldo_base = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    
    def __str__(self):
        return f"{self.user.username} - {self.rol}"

class RegistroAsistencia(models.Model):
    empleado = models.ForeignKey(PerfilEmpleado, on_delete=models.CASCADE, related_name='asistencias')
    entrada = models.DateTimeField(auto_now_add=True)
    salida = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.empleado.user.username} - {self.entrada.date()}"

class RepartoPropina(models.Model):
    empleado = models.ForeignKey(PerfilEmpleado, on_delete=models.CASCADE)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    motivo = models.CharField(max_length=255, default='Cierre de turno')

    def __str__(self):
        return f"Propina {self.empleado.user.username}: {self.monto}"