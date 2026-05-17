import pandas as pd
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier

# Importar procesamiento
from procesamiento import limpiar_datos


# =========================
# RANDOM FOREST
# =========================

def entrenar_random_forest(df):

    # Variable objetivo
    df["Compra_Alta"] = (
        df["Total"] > df["Total"].mean()
    ).astype(int)

    # Variables predictoras
    X = df[[
        "Cantidad",
        "Precio_Unitario"
    ]]

    # Variable objetivo
    y = df["Compra_Alta"]

    # División entrenamiento/prueba
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # Modelo
    modelo = RandomForestClassifier()

    # Entrenamiento
    modelo.fit(X_train, y_train)

    print("\n✅ Random Forest entrenado")

    return modelo, X_test, y_test


# =========================
# REGRESIÓN LINEAL
# =========================

def entrenar_regresion(df):

    X = df[["Cantidad"]]

    y = df["Total"]

    modelo = LinearRegression()

    modelo.fit(X, y)

    print("\n✅ Regresión Lineal entrenada")

    return modelo


# =========================
# DECISION TREE
# =========================

def entrenar_decision_tree(df):

    df["Compra_Alta"] = (
        df["Total"] > df["Total"].mean()
    ).astype(int)

    X = df[[
        "Cantidad",
        "Precio_Unitario"
    ]]

    y = df["Compra_Alta"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    modelo = DecisionTreeClassifier()

    modelo.fit(X_train, y_train)

    print("\n✅ Decision Tree entrenado")

    return modelo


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
        # ENTRENAR MODELOS
        # =========================

        modelo_rf, X_test, y_test = entrenar_random_forest(df)

        modelo_rl = entrenar_regresion(df)

        modelo_dt = entrenar_decision_tree(df)

        print("\n===== MODELOS ENTRENADOS =====")

        print("✔ Random Forest")
        print("✔ Regresión Lineal")
        print("✔ Decision Tree")

    except FileNotFoundError:

        print("\n❌ ERROR:")
        print("No se encontró ventas.xlsx")

    except Exception as e:

        print(f"\n❌ ERROR GENERAL: {e}")