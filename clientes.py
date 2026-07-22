"""
clientes.py
Wrappers para los menús de clientes, instructores y vehículos.
"""

from menus.clientes_menu import registrar_cliente, consultar_clientes
from menus.instructores_menu import registrar_instructor, consultar_instructores
from menus.vehiculos_menu import registrar_vehiculo, consultar_vehiculos

__all__ = [
    "registrar_cliente",
    "consultar_clientes",
    "registrar_instructor",
    "consultar_instructores",
    "registrar_vehiculo",
    "consultar_vehiculos",
]
