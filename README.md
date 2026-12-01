# Visor de Base de Datos MySQL con Tkinter

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-306998?style=for-the-badge)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![PyMySQL](https://img.shields.io/badge/PyMySQL-MySQL%20Driver-orange?style=for-the-badge)

**Laboratorio universitario de gestión y administración de información**

**Maestría en ingeniería** · **Universidad Santo Tomás - Tunja**

</div>

---

## Información académica

| Campo | Información |
|---|---|
| **Estudiante** | Diego Fernando Rodriguez |
| **Programa** | Maestría en ingeniería |
| **Institución** | Universidad Santo Tomás, Tunja |
| **Asignatura** | Gestión y administración de la información |
| **Fecha de entrega** | 30 de noviembre de 2026 |

## Descripción del proyecto

Aplicación escrita en Python que establece una conexión mediante variables de entorno a una base de datos MySQL alojada en Clever Cloud. La solución ofrece una interfaz gráfica desarrollada con Tkinter para consultar y visualizar registros de tablas relacionadas con productos, clientes, países y ventas.

Además, incluye un programa de consola que permite comprobar la conexión, identificar las tablas disponibles y mostrar el contenido almacenado.

## Funcionalidades

- Conexión remota a una base de datos MySQL.
- Configuración de credenciales mediante el archivo `.env`.
- Visualización de registros en tablas interactivas.
- Navegación por pestañas para cada tabla consultada.
- Barras de desplazamiento horizontal y vertical.
- Botón de actualización independiente para cada tabla.
- Conteo de registros cargados.
- Consultas mediante cursores con resultados en formato diccionario.
- Mensajes claros ante errores de conexión o consulta.
- Cierre seguro de la conexión al salir de la aplicación.
- Versión de consola para diagnóstico y comprobación de datos.

## Arquitectura general

```mermaid
flowchart LR
    A[Usuario] --> B[Interfaz Tkinter]
    B --> C[PyMySQL]
    C --> D[Variables .env]
    C --> E[(Base de datos MySQL)]
    E --> F[productos]
    E --> G[clientes]
    E --> H[paises]
    E --> I[ventas]
    E --> J[articulos_x_venta]
```

### Flujo de ejecución de la interfaz gráfica

```mermaid
sequenceDiagram
    participant U as Usuario
    participant A as Aplicación Tkinter
    participant P as PyMySQL
    participant D as MySQL en Clever Cloud

    U->>A: Ejecutar visor_mysql_tkinter.py
    A->>P: Cargar variables desde .env
    P->>D: Solicitar conexión
    D-->>P: Confirmar conexión y versión
    P-->>A: Entregar estado de conexión
    A->>P: Consultar cada tabla
    P->>D: Ejecutar SELECT *
    D-->>P: Devolver registros y columnas
    P-->>A: Transformar datos
    A-->>U: Mostrar pestañas y tablas
```

## Estructura del proyecto

```text
visualizacion/
├── .env                     # Variables de conexión
├── .gitignore               # Archivos excluidos del control de versiones
├── conexion.py              # Consulta y diagnóstico desde consola
├── visor_mysql_tkinter.py   # Interfaz gráfica principal
├── visual.py                # Archivo experimental
├── requirements.txt         # Dependencias del proyecto
├── mi_entorno/              # Entorno virtual local
└── README.md                # Documentación del proyecto
```

## Tablas administradas

| Tabla | Contenido esperado |
|---|---|
| `productos` | Información de los productos disponibles |
| `clientes` | Datos generales de los clientes |
| `paises` | Catálogo de países |
| `ventas` | Registro de operaciones de venta |
| `articulos_x_venta` | Relación de artículos asociados a cada venta |

## Tecnologías utilizadas

- **Python 3**
- **Tkinter** y `ttk` para la interfaz gráfica.
- **PyMySQL** como controlador MySQL.
- **python-dotenv** para cargar variables de entorno.
- **MySQL** como sistema gestor de la base de datos.
- **Clever Cloud** como proveedor de la base de datos remota.
- **NumPy** incluido en `visual.py`.

## Instalación y configuración

### 1. Crear y activar un entorno virtual

```bash
python3 -m venv mi_entorno
source mi_entorno/bin/activate
```

En Windows:

```bash
mi_entorno\Scripts\activate
```

### 2. Instalar las librerías

El archivo `requirements.txt` contiene las dependencias externas del proyecto:

```bash
pip install -r requirements.txt
```

Esto instala **PyMySQL**, **python-dotenv** y **NumPy**. Si prefieres instalarlas individualmente:

```bash
pip install PyMySQL python-dotenv numpy
```

`tkinter` y `ttk` forman parte de la biblioteca estándar de Python y no se instalan con `pip`. En algunas distribuciones de Linux puede ser necesario instalar el paquete del sistema `python3-tk`.

### 3. Configurar el archivo `.env`

En la raíz del proyecto, crea un archivo llamado `.env` con las variables que utiliza la aplicación:

```env
MYSQL_ADDON_HOST=tu_host_mysql
MYSQL_ADDON_DB=nombre_de_tu_base_de_datos
MYSQL_ADDON_USER=tu_usuario_mysql
MYSQL_ADDON_PASSWORD=define_este_valor_localmente
MYSQL_ADDON_PORT=3306
```

Reemplaza los valores de ejemplo con los datos de conexión entregados por el proveedor de MySQL. La contraseña debe configurarse únicamente en el `.env` local; no la incluyas en el README ni en capturas o archivos compartidos. El puerto es `3306` por defecto; `visor_mysql_tkinter.py` también lo usa como valor predeterminado si no se define.

El archivo `.env` está excluido mediante `.gitignore`. No publiques ni compartas ese archivo: contiene credenciales de acceso a la base de datos.

## Ejecución

### Interfaz gráfica

```bash
python visor_mysql_tkinter.py
```

La aplicación muestra una ventana con el estado de la conexión, una pestaña por tabla, los nombres de las columnas, los registros almacenados y el total de filas cargadas.

### Consulta desde consola

```bash
python conexion.py
```

Este programa imprime la versión de MySQL, las tablas disponibles y los registros de las tablas principales.

## Consideraciones de seguridad

- Las credenciales deben mantenerse fuera del código fuente.
- El repositorio debe excluir el archivo `.env`.
- Si las credenciales ya fueron compartidas o subidas a un repositorio, deben rotarse inmediatamente.
- La aplicación puede ampliarse con cifrado de transporte mediante certificados SSL proporcionados por Clever Cloud.

## Posibles mejoras

- Implementar filtros y búsqueda por campo.
- Agregar formularios para insertar, editar y eliminar registros.
- Validar y parametrizar todas las consultas.
- Mostrar indicadores y gráficas de las ventas.
- Incorporar paginación para tablas con muchos registros.
- Registrar eventos y errores en un archivo de log.
- Crear pruebas automatizadas para la conexión y las consultas.
- Separar la configuración entre presentación y acceso a datos.

## Requisitos mínimos

- Python 3.10 o superior recomendado.
- Acceso a Internet para conectarse a Clever Cloud.
- Base de datos MySQL con las tablas configuradas.
- Permisos de consulta sobre esas tablas.
- Sistema operativo compatible con Tkinter.

---

<div align="center">

**Universidad Santo Tomás - Tunja**  
**Maestría en ingeniería**

*Diego Fernando Rodriguez · 11-30-2026*

</div>
