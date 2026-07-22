# Academia DriveSafe

Aplicación de consola para registrar clientes, instructores y vehículos, programar citas de práctica, registrar asistencia y consultar historial.

## Estructura del proyecto

- `main.py`: punto de entrada con el menú principal.
- `ayuda.py`: muestra ayuda de uso.
- `clientes.py`: wrapper para los menús de clientes e instructores.
- `citas.py`: wrapper para los menús de citas.
- `menus/`: implementaciones de menús por área.
- `logica/`: lógica de negocio y reglas de validación.
- `persistencia/`: persistencia JSON en `data/`.
- `validaciones/`: validaciones de consola.
- `interfaz/`: utilidades de consola (limpiar pantalla, pausar).
- `data/`: datos persistentes en archivos JSON.

## Uso

1. Ejecutar:

```bash
python main.py
```

2. Seleccionar una opción del menú.
3. Al registrar clientes, ingrese nombre completo con al menos 6 caracteres.
4. Al registrar un vehículo, si el propietario es cliente se pedirá el documento.
5. Al programar citas, seleccione un alias de vehículo (`carro1`, `carro2`, `moto1`, ...).
6. Después de cada acción, presione Enter para continuar.

## Datos persistentes

- `data/clientes.json`
- `data/instructores.json`
- `data/vehiculos.json`
- `data/citas.json`

## Dependencias

Solo Python 3 estándar.
