import pandas as pd
import os

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# =========================
# SEGMENTACIÓN CLIENTES
# =========================

def segmentar_clientes(df):

    print("\n===== SEGMENTACIÓN CLIENTES =====")

    clientes = (
        df.groupby("Cliente")
        .agg({
            "Total": "sum",
            "Cantidad": "sum"
        })
    )

    scaler = StandardScaler()

    datos_escalados = scaler.fit_transform(clientes)

    modelo = KMeans(
        n_clusters=3,
        random_state=42
    )

    clientes["Cluster"] = modelo.fit_predict(
        datos_escalados
    )

    print("\n📊 Clientes Segmentados:")

    print(clientes.head(10))

    return clientes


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

        segmentar_clientes(df)

    except Exception as e:

        print(f"\n❌ ERROR: {e}")