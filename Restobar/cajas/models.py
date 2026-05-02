from django.db import models
from salon.models import Pedido
from clientes.models import Cliente

class Pago(models.Model):
    METODO_PAGO = (
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
        ('transferencia', 'Transferencia'),
        ('otros', 'Otros'),
    )
    
    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name='pago')
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True)
    monto_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    propina = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    metodo = models.CharField(max_length=20, choices=METODO_PAGO, default='efectivo')
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pago {self.id} - Total: {self.monto_total}"

class ComprobanteElectronico(models.Model):
    TIPO_DOC = (
        ('boleta', 'Boleta Electrónica'),
        ('factura', 'Factura Electrónica'),
    )
    
    pago = models.OneToOneField(Pago, on_delete=models.CASCADE, related_name='comprobante')
    tipo = models.CharField(max_length=10, choices=TIPO_DOC, default='boleta')
    folio = models.CharField(max_length=50, unique=True, default='0')
    xml_generado = models.TextField(blank=True, null=True)
    track_id = models.CharField(max_length=100, blank=True, null=True)
    estado_sii = models.CharField(max_length=50, default='Pendiente') # Ejemplo Chile (SII)
    fecha_emision = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} - {self.folio}"