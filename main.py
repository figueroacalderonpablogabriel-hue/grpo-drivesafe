
from interfaz.consola import limpiar_pantalla
from ayuda import mostrar_ayuda
from clientes import (
    registrar_cliente,
    consultar_clientes,
    registrar_instructor,
    consultar_instructores,
    registrar_vehiculo,
    consultar_vehiculos,
)
from citas import (
    programar_cita,
    consultar_citas,
    registrar_asistencia,
    historial_cliente,
)


def mostrar_menu():
    limpiar_pantalla()
    print("""
--- | MENÚ PRINCIPAL |---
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
""")


def ejecutar_opcion(opcion):
    if opcion == "1":
        registrar_cliente()
    elif opcion == "2":
        consultar_clientes()
    elif opcion == "3":
        registrar_instructor()
    elif opcion == "4":
        consultar_instructores()
    elif opcion == "5":
        registrar_vehiculo()
    elif opcion == "6":
        consultar_vehiculos()
    elif opcion == "7":
        programar_cita()
    elif opcion == "8":
        consultar_citas()
    elif opcion == "9":
        registrar_asistencia()
    elif opcion == "10":
        historial_cliente()
    elif opcion == "11":
        mostrar_ayuda()
    else:
        print("Opción inválida. Intente nuevamente.")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("Saliendo...")
            break
        ejecutar_opcion(opcion)


if __name__ == "__main__":
    main()
