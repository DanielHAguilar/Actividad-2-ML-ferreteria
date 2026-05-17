import pandas as pd
import os
import numpy as np

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    mean_squared_error
)

# Importar módulos
from procesamiento import limpiar_datos
from model_ML import entrenar_random_forest


# =========================
# EVALUAR CLASIFICACIÓN
# =========================

def evaluar_modelo(modelo, X_test, y_test):

    # Predicciones
    predicciones = modelo.predict(X_test)

    # Métricas
    accuracy = accuracy_score(y_test, predicciones)

    precision = precision_score(y_test, predicciones)

    recall = recall_score(y_test, predicciones)

    f1 = f1_score(y_test, predicciones)

    # Mostrar
    print("\n===== MÉTRICAS MODELO =====")

    print(f"Accuracy : {accuracy:.2f}")

    print(f"Precision: {precision:.2f}")

    print(f"Recall   : {recall:.2f}")

    print(f"F1 Score : {f1:.2f}")


# =========================
# EVALUAR REGRESIÓN
# =========================

def evaluar_regresion(y_real, y_pred):

    rmse = np.sqrt(
        mean_squared_error(
            y_real,
            y_pred
        )
    )

    print(f"\nRMSE: {rmse:.2f}")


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

        # Cargar datos
        df = pd.read_excel(ruta)

        print("\n📂 Archivo cargado correctamente")

        # Procesar datos
        df = limpiar_datos(df)

        # =========================
        # ENTRENAR MODELO
        # =========================

        modelo, X_test, y_test = entrenar_random_forest(df)

        # =========================
        # EVALUAR
        # =========================

        evaluar_modelo(
            modelo,
            X_test,
            y_test
        )

    except FileNotFoundError:

        print("\n❌ ERROR:")
        print("No se encontró ventas.xlsx")

    except Exception as e:

        print(f"\n❌ ERROR GENERAL: {e}")