import pandas as pd
import os
import sys

# Agregar carpeta scr al path
sys.path.append(os.path.join(os.path.dirname(__file__), "scr"))

from procesamiento import limpiar_datos
from model_ML import entrenar_modelo
from recomendacion import recomendar


# =========================
# CARGAR DATOS
# =========================

def cargar_datos():
    ruta = os.path.join(os.path.dirname(__file__), "data", "ventas.xlsx")
    return pd.read_excel(ruta)


# =========================
# ANÁLISIS GENERAL
# =========================

def analisis_general(df):
    print("\n===== ANÁLISIS GENERAL =====")

    productos = df.groupby("Producto")["Cantidad"].sum().sort_values(ascending=False)
    print("\nProductos más vendidos:")
    print(productos.head(5))

    clientes = df.groupby("Cliente")["Cantidad"].sum().sort_values(ascending=False)
    print("\nMejor cliente:")
    print(clientes.head(1))

    categorias = df.groupby("Categoria")["Cantidad"].sum().sort_values(ascending=False)
    print("\nCategoría más importante:")
    print(categorias.head(1))

    print("\nTop 3 clientes potenciales:")
    print(clientes.head(3))


# =========================
# RECOMENDACIONES
# =========================

def generar_recomendaciones(df):
    print("\n===== RECOMENDACIONES =====")

    modelo, matriz, le = entrenar_modelo(df)

    # Tomamos 3 clientes
    clientes = list(matriz.index[:3])

    for cliente in clientes:
        try:
            # LLAMADA CORRECTA (SIN ERROR)
            recs = recomendar(cliente, modelo, matriz, le, df)

            print(f"\n{cliente}")
            print("Recomendaciones:")

            for r in recs:
                print(f" - {r}")

        except Exception as e:
            print(f"\nError con {cliente}: {e}")


# =========================
# MAIN
# =========================

if __name__ == "__main__":
    try:
        df = cargar_datos()
        df = limpiar_datos(df)

        analisis_general(df)
        generar_recomendaciones(df)

    except Exception as e:
        print(f"Error general: {e}")