import pandas as pd
import os

# =========================
# FEATURE ENGINEERING
# =========================

def crear_features(df):

    print("\n===== FEATURE ENGINEERING =====")

    # =========================
    # FECHAS
    # =========================

    df["Fecha"] = pd.to_datetime(df["Fecha"])

    df["Mes"] = df["Fecha"].dt.month

    df["Dia"] = df["Fecha"].dt.day

    df["Año"] = df["Fecha"].dt.year

    df["Dia_Semana"] = df["Fecha"].dt.day_name()

    # =========================
    # VARIABLES NUEVAS
    # =========================

    df["Total"] = (
        df["Cantidad"] *
        df["Precio_Unitario"]
    )

    df["Ganancia"] = (
        df["Total"] * 0.30
    )

    df["Ticket_Alto"] = (
        df["Total"] > df["Total"].mean()
    ).astype(int)

    print("✅ Nuevas variables creadas")

    return df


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

        df = crear_features(df)

        print("\n📄 Vista de nuevas variables:")

        print(df.head())

    except Exception as e:

        print(f"\n❌ ERROR: {e}")