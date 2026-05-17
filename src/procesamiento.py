import pandas as pd
from sklearn.preprocessing import MinMaxScaler


# =========================
# FUNCIÓN PRINCIPAL
# =========================

def limpiar_datos(df):

    print("\n===== VALORES NULOS =====")
    print(df.isnull().sum())

    # =========================
    # ELIMINAR NULOS
    # =========================

    df = df.dropna().copy()

    # =========================
    # CONVERTIR FECHA
    # =========================

    df["Fecha"] = pd.to_datetime(df["Fecha"])

    # =========================
    # ELIMINAR VALORES INVÁLIDOS
    # =========================

    df = df[df["Cantidad"] > 0]

    df = df[df["Precio_Unitario"] > 0]

    # =========================
    # NUEVAS VARIABLES
    # =========================

    # Total de venta
    df["Total"] = (
        df["Cantidad"] *
        df["Precio_Unitario"]
    )

    # Mes
    df["Mes"] = df["Fecha"].dt.month

    # Día de semana
    df["Dia_Semana"] = (
        df["Fecha"]
        .dt.day_name()
    )

    # Ganancia simulada
    df["Ganancia"] = (
        df["Total"] * 0.30
    )

    # =========================
    # NORMALIZACIÓN
    # =========================

    scaler = MinMaxScaler()

    df["Cantidad_Normalizada"] = scaler.fit_transform(
        df[["Cantidad"]]
    )

    # =========================
    # CODIFICACIÓN
    # =========================

    if "Metodo_Pago" in df.columns:

        df = pd.get_dummies(
            df,
            columns=["Metodo_Pago"]
        )

    print("\n✅ DATOS PROCESADOS CORRECTAMENTE")

    return df


# =========================
# PRUEBA LOCAL
# =========================

if __name__ == "__main__":

    import os

    try:

        # Ruta del archivo Excel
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
        df_limpio = limpiar_datos(df)

        # Mostrar resultados
        print("\n===== PRIMEROS DATOS =====")
        print(df_limpio.head())

        print("\n===== COLUMNAS =====")
        print(df_limpio.columns)

        print("\n===== INFORMACIÓN =====")
        print(df_limpio.info())

    except FileNotFoundError:

        print("\n❌ ERROR:")
        print("No se encontró el archivo ventas.xlsx")

    except Exception as e:

        print(f"\n❌ ERROR GENERAL: {e}")

    