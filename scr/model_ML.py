import pandas as pd
import os
import sys
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import NearestNeighbors

# 🔧 Para evitar error de importación
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from procesamiento import limpiar_datos


# =========================
# FUNCIÓN DE ENTRENAMIENTO
# =========================

def entrenar_modelo(df):
    print("\n=== Modelo para ML ===")

    # Codificar productos
    le = LabelEncoder()
    df["Producto_ID"] = le.fit_transform(df["Producto"])

    # Matriz cliente-producto
    matriz = df.pivot_table(
        index="Cliente",
        columns="Producto_ID",
        values="Cantidad",
        fill_value=0
    )

    # Modelo
    modelo = NearestNeighbors(metric="cosine")
    modelo.fit(matriz)

    print("✅ Modelo entrenado")
    return modelo, matriz, le


# =========================
# FUNCIÓN DE GRÁFICAS
# =========================

def graficar_ventas(df):
    # Ventas por producto
    ventas_producto = df.groupby("Producto")["Cantidad"].sum().sort_values(ascending=False)

    plt.figure()
    ventas_producto.plot(kind="bar")
    plt.title("Ventas totales por producto")
    plt.xlabel("Producto")
    plt.ylabel("Cantidad vendida")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Top clientes
    ventas_cliente = df.groupby("Cliente")["Cantidad"].sum().sort_values(ascending=False).head(10)

    plt.figure()
    ventas_cliente.plot(kind="bar")
    plt.title("Top 10 clientes")
    plt.xlabel("Cliente")
    plt.ylabel("Cantidad comprada")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# =========================
# EJECUCIÓN PRINCIPAL
# =========================

if __name__ == "__main__":
    try:
        # Ruta correcta al Excel
        directorio_actual = os.path.dirname(os.path.abspath(__file__))
        ruta_archivo = os.path.join(directorio_actual, "..", "data", "ventas.xlsx")

        # Cargar datos
        df = pd.read_excel(ruta_archivo)
        print("\n📂 Datos cargados correctamente")

        # Limpiar datos
        df = limpiar_datos(df)

        # Entrenar modelo
        modelo, matriz, le = entrenar_modelo(df)

        # Mostrar matriz
        print("\n📊 Vista de la matriz cliente-producto:")
        print(matriz.head())

        # Graficar
        graficar_ventas(df)

    except FileNotFoundError:
        print(f"\n❌ No se encontró el archivo en:\n{ruta_archivo}")
    except Exception as e:
        print(f"\n❌ Error: {e}")