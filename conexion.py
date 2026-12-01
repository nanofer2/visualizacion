
import os
import pymysql as mysql
from dotenv import load_dotenv

load_dotenv()

conexion = None

try:
    # Conexion con Clever Cloud
    conexion = mysql.connect(
        host=os.getenv("MYSQL_ADDON_HOST"),
        database=os.getenv("MYSQL_ADDON_DB"),
        user=os.getenv("MYSQL_ADDON_USER"),
        password=os.getenv("MYSQL_ADDON_PASSWORD"),
        port=int(os.getenv("MYSQL_ADDON_PORT")),
        connect_timeout=15  # 👈 Corregido: PyMySQL usa 'connect_timeout'
    )

    if conexion:

        print("Conexion exitosa con Clever Cloud")

        cursor = conexion.cursor() #permite ejecutar consultas sql

        # Consultar version de MySQL
        cursor.execute("SELECT VERSION()")
        print("Version MySQL:", cursor.fetchone()[0])

        # Consultar las tablas existentes
        cursor.execute("SHOW TABLES")

        print("\nTABLAS DE LA BASE DE DATOS:")

        for tabla in cursor.fetchall():
            print("-", tabla[0])

        # ==================================
        # CONSULTAR TABLA Productos
        # ==================================

        print("\nREGISTROS DE LA TABLA Productos:")

        cursor.execute("SELECT * FROM productos")

        registros = cursor.fetchall()

        # Obtener nombres de columnas
        columnas = [columna[0] for columna in cursor.description]

        print("\nColumnas:", columnas)
        print("-" * 80)

        # Mostrar registros
        if registros:
            for fila in registros:
                print(fila)
        else:
            print("La tabla Productos esta vacia.")

        print("\nTotal de registros:", len(registros))

        #cursor.close()
        
        # ==================================
        # CONSULTAR TABLA clientes
        # ==================================

        print("\nREGISTROS DE LA TABLA clientes:")

        cursor.execute("SELECT * FROM clientes")

        registros = cursor.fetchall()

        # Obtener nombres de columnas
        columnas = [columna[0] for columna in cursor.description]

        print("\nColumnas:", columnas)
        print("-" * 80)

        # Mostrar registros
        if registros:
            for fila in registros:
                print(fila)
        else:
            print("La tabla clientes esta vacia.")

        print("\nTotal de registros:", len(registros))
        
        # ==================================
        # CONSULTAR TABLA paises
        # ==================================

        print("\nREGISTROS DE LA TABLA paises:")

        cursor.execute("SELECT * FROM paises")

        registros = cursor.fetchall()

        # Obtener nombres de columnas
        columnas = [columna[0] for columna in cursor.description]

        print("\nColumnas:", columnas)
        print("-" * 80)

        # Mostrar registros
        if registros:
            for fila in registros:
                print(fila)
        else:
            print("La tabla paises esta vacia.")

        print("\nTotal de registros:", len(registros))
        
         # ==================================
        # CONSULTAR TABLA paises
        # ==================================

        print("\nREGISTROS DE LA TABLA ventas:")

        cursor.execute("SELECT * FROM ventas")

        registros = cursor.fetchall()

        # Obtener nombres de columnas
        columnas = [columna[0] for columna in cursor.description]

        print("\nColumnas:", columnas)
        print("-" * 80)

        # Mostrar registros
        if registros:
            for fila in registros:
                print(fila)
        else:
            print("La tabla ventas esta vacia.")

        print("\nTotal de registros:", len(registros)) 
        
        
        # ==================================
        # CONSULTAR TABLA articulos_x_venta
        # ==================================

        print("\nREGISTROS DE LA TABLA articulos_x_venta:")

        cursor.execute("SELECT * FROM articulos_x_venta")

        registros = cursor.fetchall()

        # Obtener nombres de columnas
        columnas = [columna[0] for columna in cursor.description]

        print("\nColumnas:", columnas)
        print("-" * 80)

        # Mostrar registros
        if registros:
            for fila in registros:
                print(fila)
        else:
            print("La tabla articulos_x_venta esta vacia.")

        print("\nTotal de registros:", len(registros))              
        

        cursor.close() #permitir cerrar el cursor despues de todas las consultas        

except mysql.Error as error:
    print("ERROR:", error)

finally:
    if 'conexion' in locals() and conexion:
     conexion.close()
     print("Conexión cerrada de forma segura.")
