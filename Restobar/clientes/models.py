from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    apellido = models.CharField(max_length=150, blank=True, null=True)
    rut_dni = models.CharField(max_length=20, unique=True, verbose_name="RUT/DNI")
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    puntos_acumulados = models.IntegerField(default=0)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.nombre} {self.apellido if self.apellido else ''} ({self.rut_dni})"

class HistorialPuntos(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='historial_puntos')
    cantidad = models.IntegerField()
    motivo = models.CharField(max_length=255)
    fecha = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.cliente.nombre}: {self.cantidad} pts"
