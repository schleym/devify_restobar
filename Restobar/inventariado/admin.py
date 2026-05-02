from django.contrib import admin
from .models import CategoriaInsumo, Insumo, MovimientoInventario

admin.site.register(CategoriaInsumo)
admin.site.register(Insumo)
admin.site.register(MovimientoInventario)