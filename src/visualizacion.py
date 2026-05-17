import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# VISUALIZACIONES AVANZADAS
# =========================

def graficar_dashboard(df):

    # =========================
    # VENTAS POR CATEGORÍA
    # =========================

    plt.figure(figsize=(10,5))

    categoria = (
        df.groupby("Categoria")["Total"]
        .sum()
    )

    categoria.plot(
        kind="bar",
        color="skyblue"
    )

    plt.title("Ventas por Categoría")

    plt.ylabel("Ventas")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()

    # =========================
    # HEATMAP
    # =========================

    plt.figure(figsize=(8,6))

    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Mapa de Correlación")

    plt.show()

    # =========================
    # DISTRIBUCIÓN
    # =========================

    plt.figure(figsize=(8,5))

    sns.histplot(
        df["Total"],
        bins=20,
        kde=True
    )

    plt.title("Distribución de Ventas")

    plt.show()


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    try:

        ruta = os.path.join(
            os.path.dirname(__file__),
            "..",
            "data",
            "ventas.xlsx"
        )

        df = pd.read_excel(ruta)

        df["Total"] = (
            df["Cantidad"] *
            df["Precio_Unitario"]
        )

        graficar_dashboard(df)

    except Exception as e:

        print(f"\n❌ ERROR: {e}")