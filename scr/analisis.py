import pandas as pd
import os
import sys

# 🔧 Para evitar error de importación
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from procesamiento import limpiar_datos

# =========================
# FUNCIONES DE ANÁLISIS
# =========================

def ventas_por_producto(df):
    print("\n=== Ventas por producto ===")
    resultado = df.groupby("Producto")["Cantidad"].sum().sort_values(ascending=False)
    print(resultado)


def mejores_clientes(df):
    print("\n=== Mejores clientes ===")
    resultado = df.groupby("Cliente")["Cantidad"].sum().sort_values(ascending=False)
    print(resultado)


# =========================
# CARGA DE DATOS
# =========================

def cargar_datos():
    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_archivo = os.path.join(directorio_actual, "..", "data", "ventas.xlsx")

    df = pd.read_excel(ruta_archivo)
    return df


# =========================
# EJECUCIÓN PRINCIPAL
# =========================

if __name__ == "__main__":
    df = cargar_datos()
    df = limpiar_datos(df)

    ventas_por_producto(df)
    mejores_clientes(df)