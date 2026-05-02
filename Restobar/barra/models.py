from django.db import models

class OrdenBarra(models.Model):
    pedido = models.ForeignKey('salon.Pedido', on_delete=models.CASCADE)
    estado = models.CharField(max_length=50, default='pendiente')

    def __str__(self):
        return f"Barra Pedido {self.pedido.id} - {self.estado}"