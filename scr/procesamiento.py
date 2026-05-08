import pandas as pd

def limpiar_datos(df):
    print("\nValores nulos antes:")
    print(df.isnull().sum())

    df = df.dropna().copy()
    df["Fecha"] = pd.to_datetime(df["Fecha"])

    df = df[df["Cantidad"] > 0]
    df = df[df["Precio_Unitario"] > 0]

    print("\n¡Datos limpios con éxito!")
    return df


# 🔧 SOLO PARA PRUEBA (no se ejecuta al importar)
if __name__ == "__main__":
    import os

    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_archivo = os.path.join(directorio_actual, "..", "data", "ventas.xlsx")

    df = pd.read_excel(ruta_archivo)
    df = limpiar_datos(df)

    print(df.head())