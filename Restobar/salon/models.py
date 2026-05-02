from django.db import models

import uuid

class Mesa(models.Model):
    numero = models.IntegerField(unique=True)
    estado = models.CharField(max_length=50, default='libre')
    qr_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    def __str__(self):
        return f"Mesa {self.numero}"

class Pedido(models.Model):
    mesa = models.ForeignKey(Mesa, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=50, default='pendiente')

class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    item = models.ForeignKey('carta.Producto', on_delete=models.CASCADE)
    cantidad = models.IntegerField()
    precio = models.IntegerField()

    def subtotal(self):
        return self.cantidad * self.precio