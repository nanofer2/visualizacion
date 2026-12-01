import os
import tkinter as tk
from tkinter import ttk, messagebox

import pymysql
from dotenv import load_dotenv

load_dotenv()

# Tablas que se consultan en tu script original
TABLAS = [
    "productos",
    "clientes",
    "paises",
    "ventas",
    "articulos_x_venta",
]


def conectar():
    """Abre la conexión usando las variables definidas en el archivo .env."""
    return pymysql.connect(
        host=os.getenv("MYSQL_ADDON_HOST"),
        database=os.getenv("MYSQL_ADDON_DB"),
        user=os.getenv("MYSQL_ADDON_USER"),
        password=os.getenv("MYSQL_ADDON_PASSWORD"),
        port=int(os.getenv("MYSQL_ADDON_PORT", "3306")),
        connect_timeout=15,
        cursorclass=pymysql.cursors.DictCursor,
        # Si Clever Cloud exige SSL, configura aquí ssl_ca/ssl_verify_cert
        # según los parámetros que te haya proporcionado el proveedor.
    )


class VisorBaseDatos:
    def __init__(self, root):
        self.root = root
        self.root.title("Visor de base de datos MySQL")
        self.root.geometry("1100x650")
        self.root.minsize(750, 450)

        self.conexion = None
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.estado = tk.StringVar(value="Conectando...")
        ttk.Label(root, textvariable=self.estado, anchor="w").pack(
            fill="x", padx=10, pady=(0, 8)
        )

        self.frames = {}
        self.arboles = {}

        self.conectar_y_cargar()

    def conectar_y_cargar(self):
        try:
            self.conexion = conectar()
            with self.conexion.cursor() as cursor:
                cursor.execute("SELECT VERSION() AS version")
                version = cursor.fetchone()["version"]

            self.estado.set(f"Conectado a MySQL | Versión: {version}")
            self.crear_pestanas()

            for tabla in TABLAS:
                self.cargar_tabla(tabla)

        except (pymysql.MySQLError, ValueError, TypeError) as error:
            self.estado.set("No se pudo conectar")
            messagebox.showerror(
                "Error de conexión",
                f"No fue posible conectar o cargar la base de datos.\n\n{error}\n\n"
                "Verifica las variables MYSQL_ADDON_* de tu archivo .env."
            )
            if self.conexion:
                self.conexion.close()
                self.conexion = None

    def crear_pestanas(self):
        for tabla in TABLAS:
            frame = ttk.Frame(self.notebook)
            self.frames[tabla] = frame
            self.notebook.add(frame, text=tabla)

            barra = ttk.Frame(frame)
            barra.pack(fill="x", padx=8, pady=8)

            ttk.Button(
                barra,
                text="Actualizar",
                command=lambda nombre=tabla: self.cargar_tabla(nombre)
            ).pack(side="left")

            total = tk.StringVar(value="Registros: 0")
            ttk.Label(barra, textvariable=total).pack(side="right")
            frame.total_var = total

            contenedor = ttk.Frame(frame)
            contenedor.pack(fill="both", expand=True, padx=8, pady=(0, 8))

            arbol = ttk.Treeview(contenedor, show="headings")
            scroll_y = ttk.Scrollbar(
                contenedor, orient="vertical", command=arbol.yview
            )
            scroll_x = ttk.Scrollbar(
                contenedor, orient="horizontal", command=arbol.xview
            )
            arbol.configure(
                yscrollcommand=scroll_y.set,
                xscrollcommand=scroll_x.set
            )

            arbol.grid(row=0, column=0, sticky="nsew")
            scroll_y.grid(row=0, column=1, sticky="ns")
            scroll_x.grid(row=1, column=0, sticky="ew")
            contenedor.rowconfigure(0, weight=1)
            contenedor.columnconfigure(0, weight=1)

            self.arboles[tabla] = arbol

    def cargar_tabla(self, tabla):
        arbol = self.arboles[tabla]

        # Limpiar datos y columnas previas
        arbol.delete(*arbol.get_children())
        arbol["columns"] = ()

        try:
            with self.conexion.cursor() as cursor:
                # Los nombres de tabla proceden de la lista fija TABLAS.
                cursor.execute(f"SELECT * FROM `{tabla}`")
                registros = cursor.fetchall()
                columnas = [columna[0] for columna in cursor.description]

            arbol["columns"] = columnas

            for columna in columnas:
                arbol.heading(columna, text=columna)
                arbol.column(columna, width=140, minwidth=80, stretch=True)

            for fila in registros:
                valores = [
                    "" if fila[columna] is None else str(fila[columna])
                    for columna in columnas
                ]
                arbol.insert("", "end", values=valores)

            self.frames[tabla].total_var.set(
                f"Registros: {len(registros)}"
            )

        except pymysql.MySQLError as error:
            self.frames[tabla].total_var.set("Error al consultar")
            messagebox.showerror(
                f"Error en tabla {tabla}",
                f"No se pudo consultar la tabla '{tabla}'.\n\n{error}"
            )

    def cerrar(self):
        if self.conexion:
            self.conexion.close()
        self.root.destroy()


if __name__ == "__main__":
    ventana = tk.Tk()
    app = VisorBaseDatos(ventana)
    ventana.protocol("WM_DELETE_WINDOW", app.cerrar)
    ventana.mainloop()
