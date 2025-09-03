# Inventario de Tienda (Consola en Python)

Aplicación de consola en **Python** para gestionar un inventario sencillo de una tienda o librería.  
Permite registrar productos con nombre, cantidad, precio y código, almacenarlos en un archivo y realizar operaciones básicas sobre ellos.

---

## Características
- Consultar el inventario completo.
- Buscar productos por código.
- Agregar nuevos productos.
- Modificar stock existente (aumentar o disminuir).
- Actualizar precios.
- Eliminar productos.
- Persistencia en archivos txt dentro de la carpeta `data/`.

---

## Estructura del proyecto

```text
inventario_tienda/
├─ src/
│  └─ inventory/
│     ├─ __init__.py
│     ├─ models.py        # Clase Product
│     ├─ repository.py    # Manejo de archivos txt
│     ├─ services.py      # Lógica de negocio
│     └─ cli.py           # Menú interactivo en consola
├─ data/
│  └─ inventory.txt       # Archivo de datos (se crea si no existe)
├─ main.py                # Punto de entrada
├─ requirements.txt       # Dependencias del proyecto
├─ .env                   # Variables de entorno
└─ README.md              # Este archivo
```

---

## Instalación

1. Clonar el repositorio:
   git clone https://github.com/tu-usuario/inventario.git
   cd inventario
2. Crear un entorno virtual (opcional pero recomendado):
   python -m venv venv
   source venv/bin/activate  # En Linux/Mac
   venv\Scripts\activate  # En Windows
3. Instalar las dependencias:
   pip install -r requirements.txt
4. Configurar las variables de entorno:
   .env
5. Ejecutar la aplicación:
   python main.py

---

## Configuración con .env
El proyecto soporta variables de entorno mediante python-dotenv.
Ejemplo de archivo .env:

INVENTORY_PATH=data/inventory.txt
