import pandas as pd
import os

# Importar módulos
from procesamiento import limpiar_datos
from model_ML import entrenar_random_forest


# =========================
# PRODUCTOS RELACIONADOS
# =========================

productos_relacionados = {

    "Taladro": [
        "Brocas",
        "Tornillos",
        "Extensiones"
    ],

    "Laptop": [
        "Mouse",
        "Teclado",
        "Funda"
    ],

    "Martillo": [
        "Clavos",
        "Guantes"
    ]
}


# =========================
# RECOMENDACIONES IA
# =========================

def recomendar_productos(df):

    print("\n===== RECOMENDACIONES IA =====")

    # =========================
    # CLIENTES TOP
    # =========================

    clientes = (
        df.groupby("Cliente")["Total"]
        .sum()
        .sort_values(ascending=False)
    )

    top_clientes = clientes.head(3).index

    for cliente in top_clientes:

        print(f"\n👤 Cliente: {cliente}")

        # =========================
        # PRODUCTO FAVORITO
        # =========================

        compras_cliente = df[
            df["Cliente"] == cliente
        ]

        producto_favorito = (
            compras_cliente
            .groupby("Producto")["Cantidad"]
            .sum()
            .sort_values(ascending=False)
            .index[0]
        )

        print(f"🛒 Producto favorito: {producto_favorito}")

        recomendaciones_finales = []

        # =========================
        # RECOMENDACIONES CONTEXTUALES
        # =========================

        if producto_favorito in productos_relacionados:

            recomendaciones_finales.append(
                "\n🧠 Productos complementarios:"
            )

            for p in productos_relacionados[producto_favorito]:

                recomendaciones_finales.append(
                    f"✅ {p}"
                )

        else:

            recomendaciones_finales.append(
                "💸 Descuento personalizado"
            )

            recomendaciones_finales.append(
                "📦 Promoción en productos similares"
            )

        # =========================
        # MOSTRAR
        # =========================

        for r in recomendaciones_finales:

            print(r)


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

        # Ejecutar recomendaciones
        recomendar_productos(df)

    except FileNotFoundError:

        print("\n❌ ERROR:")
        print("No se encontró ventas.xlsx")

    except Exception as e:

        print(f"\n❌ ERROR GENERAL: {e}")