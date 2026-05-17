import pandas as pd
import os
import numpy as np

from sklearn.linear_model import LinearRegression

# Importar procesamiento
from procesamiento import limpiar_datos


# =========================
# PREDICCIÓN DE VENTAS
# =========================

def predecir_ventas(df):

    # Agrupar ventas por mes
    ventas_mes = (
        df.groupby("Mes")["Total"]
        .sum()
    )

    print("\n===== VENTAS POR MES =====")
    print(ventas_mes)

    # =========================
    # VARIABLES
    # =========================

    X = np.array(
        ventas_mes.index
    ).reshape(-1, 1)

    y = ventas_mes.values

    # =========================
    # MODELO
    # =========================

    modelo = LinearRegression()

    modelo.fit(X, y)

    print("\n✅ Modelo entrenado")

    # =========================
    # PREDICCIÓN FUTURA
    # =========================

    siguiente_mes = np.array([[13]])

    prediccion = modelo.predict(
        siguiente_mes
    )

    print("\n===== PREDICCIÓN =====")

    print(
        f"Ventas estimadas próximo mes: "
        f"{prediccion[0]:.2f}"
    )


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

        # Ejecutar predicción
        predecir_ventas(df)

    except FileNotFoundError:

        print("\n❌ ERROR:")
        print("No se encontró ventas.xlsx")

    except Exception as e:

        print(f"\n❌ ERROR GENERAL: {e}")