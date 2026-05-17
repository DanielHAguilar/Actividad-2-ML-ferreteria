import pandas as pd
import os
import sys

# =========================
# AGREGAR SRC AL PATH
# =========================

sys.path.append(
    os.path.join(
        os.path.dirname(__file__),
        "src"
    )
)

# =========================
# IMPORTAR MÓDULOS
# =========================

from procesamiento import limpiar_datos

from analisis import (
    ventas_por_mes,
    mejores_clientes,
    productos_rentables,
    heatmap_correlacion,
    distribucion_ventas
)

from model_ML import (
    entrenar_random_forest,
    entrenar_regresion,
    entrenar_decision_tree
)

from evaluation import (
    evaluar_modelo
)

from forecasting import (
    predecir_ventas
)

from recomendacion import (
    recomendar_productos
)

# =========================
# CARGAR DATOS
# =========================

def cargar_datos():

    ruta = os.path.join(
        os.path.dirname(__file__),
        "data",
        "ventas.xlsx"
    )

    return pd.read_excel(ruta)


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    try:

        print("\n🚀 INICIANDO SISTEMA IA FERRETERÍA")

        # =========================
        # CARGA DE DATOS
        # =========================

        df = cargar_datos()

        print("\n📂 Datos cargados correctamente")

        # =========================
        # LIMPIEZA
        # =========================

        df = limpiar_datos(df)

        # =========================
        # ANÁLISIS
        # =========================

        print("\n===== ANÁLISIS GENERAL =====")

        ventas_por_mes(df)

        mejores_clientes(df)

        productos_rentables(df)

        heatmap_correlacion(df)

        distribucion_ventas(df)

        # =========================
        # MACHINE LEARNING
        # =========================

        print("\n===== MACHINE LEARNING =====")

        modelo, X_test, y_test = entrenar_random_forest(df)

        entrenar_regresion(df)

        entrenar_decision_tree(df)

        # =========================
        # EVALUACIÓN
        # =========================

        evaluar_modelo(
            modelo,
            X_test,
            y_test
        )

        # =========================
        # FORECASTING
        # =========================

        predecir_ventas(df)

        # =========================
        # RECOMENDACIONES IA
        # =========================

        recomendar_productos(df)

        print("\n✅ SISTEMA COMPLETADO EXITOSAMENTE")

    except FileNotFoundError:

        print("\n❌ ERROR:")
        print("No se encontró ventas.xlsx")

    except Exception as e:

        print(f"\n❌ ERROR GENERAL: {e}")