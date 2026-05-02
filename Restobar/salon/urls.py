from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='salon_mesas'),
    path('pedido/', views.pedido, name='salon_pedido'),
    path('crear-pedido/', views.crear_pedido, name='salon_crear_pedido'),
    path('agregar-item/', views.agregar_item, name='salon_agregar_item'),
    path('reservas/', views.reservas, name='salon_reservas'),
    path('menu/<uuid:token>/', views.menu_digital, name='menu_digital'),
]
