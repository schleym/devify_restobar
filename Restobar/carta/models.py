from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.nombre

class Producto(models.Model):
    ESTADO_CHOICES = (
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
    )
    
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    costo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='productos')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='activo')
    foto = models.ImageField(upload_to='productos/', null=True, blank=True)
    
    # Opciones avanzadas sugeridas en Hacer.md
    tamano = models.CharField(max_length=50, blank=True, null=True, help_text="Ej: Pequeño, Mediano, Grande, 750ml")
    es_picante = models.BooleanField(default=False)
    
    def __str__(self):
        return self.nombre

class Promocion(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    precio_promocional = models.DecimalField(max_digits=10, decimal_places=2)
    productos = models.ManyToManyField(Producto, related_name='promociones')
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    estado = models.BooleanField(default=True, help_text="Activo/Inactivo")
    
    def __str__(self):
        return self.nombre