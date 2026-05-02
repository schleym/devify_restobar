from django.db import models

class CategoriaInsumo(models.Model):
    nombre = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nombre

class Insumo(models.Model):
    UNIDADES = (
        ('kg', 'Kilogramos'),
        ('l', 'Litros'),
        ('un', 'Unidades'),
        ('g', 'Gramos'),
        ('ml', 'Mililitros'),
    )
    
    nombre = models.CharField(max_length=150)
    categoria = models.ForeignKey(CategoriaInsumo, on_delete=models.SET_NULL, null=True)
    unidad_medida = models.CharField(max_length=10, choices=UNIDADES)
    stock_actual = models.DecimalField(max_digits=10, decimal_places=3, default=0.0)
    stock_minimo = models.DecimalField(max_digits=10, decimal_places=3, default=0.0)
    
    def __str__(self):
        return self.nombre
    
    @property
    def alerta_stock(self):
        return self.stock_actual <= self.stock_minimo

class MovimientoInventario(models.Model):
    TIPO_MOVIMIENTO = (
        ('entrada', 'Entrada (Compra)'),
        ('salida', 'Salida (Consumo/Merma)'),
    )
    
    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE, related_name='movimientos')
    tipo = models.CharField(max_length=10, choices=TIPO_MOVIMIENTO)
    cantidad = models.DecimalField(max_digits=10, decimal_places=3)
    fecha = models.DateTimeField(auto_now_add=True)
    nota = models.TextField(blank=True, null=True)
    
    # En un sistema real, aquí guardaríamos quién hizo el movimiento
    # usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def save(self, *args, **kwargs):
        # Actualizar stock actual al guardar un movimiento
        if self._state.adding:
            if self.tipo == 'entrada':
                self.insumo.stock_actual += self.cantidad
            elif self.tipo == 'salida':
                self.insumo.stock_actual -= self.cantidad
            self.insumo.save()
        super().save(*args, **kwargs)