
def mostrar_ayuda():
    print("""
--- AYUDA ---

Bienvenido a Academia DriveSafe.

Menú principal:
  1. Registrar cliente
  2. Consultar clientes
  3. Registrar instructor
  4. Consultar instructores
  5. Registrar vehículo
  6. Consultar vehículos
  7. Programar cita
  8. Consultar citas
  9. Registrar asistencia
  10. Historial de cliente
  11. Ver ayuda
  0. Salir

Registre clientes, instructores y vehículos.
Use las opciones para programar citas y controlar asistencia.
""")

"""
main.py
Punto de entrada de la aplicación Academia DriveSafe.
Ejecutar con:  python main.py
"""

from clientes import (
    registrar_cliente,
    registrar_instructor,
    registrar_vehiculo,
)
from citas import (
    programar_cita,
    consultar_citas,
    registrar_asistencia,
    historial_cliente,
    
)
from validaciones import entrada

# Note: consultas de clientes, instructores y vehículos están disponibles en clientes.py
# y se pueden agregar al menú si es necesario en el futuro.

"""
persistencia.py
Funciones genéricas para guardar y cargar datos en archivos JSON
dentro de la carpeta data/.
"""

import json
import os

# Carpeta donde se guardan todos los archivos de datos
CARPETA_DATOS = os.path.join(os.path.dirname(__file__), "data")


def _ruta(nombre_archivo):
    """Devuelve la ruta completa de un archivo dentro de data/."""
    if not os.path.exists(CARPETA_DATOS):
        os.makedirs(CARPETA_DATOS)
    return os.path.join(CARPETA_DATOS, nombre_archivo)


def cargar(nombre_archivo):
    """Carga una lista desde un archivo JSON. Si no existe, devuelve []."""
    ruta = _ruta(nombre_archivo)
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def guardar(nombre_archivo, datos):
    """Guarda una lista en un archivo JSON con formato legible."""
    ruta = _ruta(nombre_archivo)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)
        
"""
validaciones.py
Funciones de validación reutilizables en todo el proyecto.
"""

from datetime import datetime


def pedir_texto(mensaje):
    """Pide un texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("  Este campo no puede estar vacío.")


def pedir_entero(mensaje, minimo=None, maximo=None):
    """Pide un número entero, con límites opcionales."""
    while True:
        valor = input(mensaje).strip()
        if not valor.isdigit():
            print("  Ingrese un número válido.")
            continue
        numero = int(valor)
        if minimo is not None and numero < minimo:
            print(f"  El valor debe ser mayor o igual a {minimo}.")
            continue
        if maximo is not None and numero > maximo:
            print(f"  El valor debe ser menor o igual a {maximo}.")
            continue
        return numero


def pedir_opcion(mensaje, opciones):
    """Pide un valor que esté dentro de una lista de opciones válidas."""
    opciones_lower = [o.lower() for o in opciones]
    while True:
        valor = input(mensaje).strip().lower()
        if valor in opciones_lower:
            return valor
        print(f"  Opción inválida. Use: {', '.join(opciones)}")


def pedir_fecha(mensaje):
    """Pide una fecha con formato YYY-MM-DD y valida que sea real."""
    while True:
        valor = input(mensaje).strip()
        try:
            datetime.strptime(valor, "%Y-%m-%d")
            return valor
        except ValueError:
            print("  Fecha inválida. Use el formato AAAA-MM-DD (ej: 2025-07-20).")


def pedir_hora(mensaje):
    """Pide una hora con formato HH:MM y valida que sea real."""
    while True:
        valor = input(mensaje).strip()
        try:
            datetime.strptime(valor, "%H:%M")
            return valor
        except ValueError:
            print("  Hora inválida. Use el formato HH:MM (ej: 14:30).")



# Listas para almacenar datos
clientes = []
instructores = []
vehiculos_publicos = []
vehiculos_clientes = []
citas = []





# Small compatibility wrappers for older menu names
def registrar_vehiculo_cliente():
    """Wrapper: register a vehicle (keeps original menu name)."""
    registrar_vehiculo()


def registrar_vehiculo_publico():
    """Wrapper: register a vehicle (public). Uses same registrar_vehiculo flow."""
    registrar_vehiculo()


def consultar_cita():
    """Compatibility wrapper calling consultar_citas."""
    consultar_citas()  