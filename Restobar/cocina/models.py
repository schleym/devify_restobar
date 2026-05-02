from django.db import models

class OrdenCocina(models.Model):
    pedido = models.ForeignKey('salon.Pedido', on_delete=models.CASCADE)
    estado = models.CharField(max_length=50, default='pendiente')

    def __str__(self):
        return f"Cocina Pedido {self.pedido.id} - {self.estado}"