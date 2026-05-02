from django.db import models

class Configuracion(models.Model):
    clave = models.CharField(max_length=100)
    valor = models.CharField(max_length=100)

    def __str__(self):
        return self.clave

class Auditoria(models.Model):
    accion = models.CharField(max_length=100)
    fecha = models.DateTimeField(auto_now_add=True)
    usuario = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.usuario} - {self.accion}"