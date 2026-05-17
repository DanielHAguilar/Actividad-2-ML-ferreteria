import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Importar procesamiento
from procesamiento import limpiar_datos


# =========================
# VENTAS POR MES
# =========================

def ventas_por_mes(df):

    ventas = df.groupby("Mes")["Total"].sum()

    print("\n===== VENTAS POR MES =====")
    print(ventas)

    plt.figure(figsize=(8, 5))

    ventas.plot(
        kind="line",
        marker="o"
    )

    plt.title("Ventas por Mes")
    plt.xlabel("Mes")
    plt.ylabel("Ventas")

    plt.grid(True)

    plt.show()


# =========================
# CLIENTES TOP
# =========================

def mejores_clientes(df):

    clientes = (
        df.groupby("Cliente")["Total"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n===== CLIENTES TOP =====")
    print(clientes.head(10))

    plt.figure(figsize=(10,5))

    clientes.head(10).plot(kind="bar")

    plt.title("Top Clientes")
    plt.xlabel("Cliente")
    plt.ylabel("Total Comprado")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


# =========================
# PRODUCTOS RENTABLES
# =========================

def productos_rentables(df):

    productos = (
        df.groupby("Producto")["Ganancia"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n===== PRODUCTOS RENTABLES =====")
    print(productos)

    plt.figure(figsize=(10,5))

    productos.plot(kind="bar")

    plt.title("Productos Más Rentables")
    plt.xlabel("Producto")
    plt.ylabel("Ganancia")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


# =========================
# HEATMAP
# =========================

def heatmap_correlacion(df):

    plt.figure(figsize=(10, 6))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap="Blues"
    )

    plt.title("Mapa de Correlación")

    plt.show()


# =========================
# DISTRIBUCIÓN
# =========================

def distribucion_ventas(df):

    plt.figure(figsize=(8,5))

    sns.histplot(
        df["Total"],
        bins=20
    )

    plt.title("Distribución de Ventas")

    plt.xlabel("Ventas")

    plt.show()


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    try:

        # Ruta Excel
        ruta = os.path.join(
            os.path.dirname(__file__),
            "..",
            "data",
            "ventas.xlsx"
        )

        # Cargar Excel
        df = pd.read_excel(ruta)

        print("\n📂 Archivo cargado correctamente")

        # Procesar datos
        df = limpiar_datos(df)

        # =========================
        # EJECUTAR ANÁLISIS
        # =========================

        ventas_por_mes(df)

        mejores_clientes(df)

        productos_rentables(df)

        heatmap_correlacion(df)

        distribucion_ventas(df)

    except FileNotFoundError:

        print("\n❌ ERROR:")
        print("No se encontró ventas.xlsx")

    except Exception as e:

        print(f"\n❌ ERROR GENERAL: {e}")