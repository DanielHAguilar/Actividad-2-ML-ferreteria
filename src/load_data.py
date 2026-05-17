import pandas as pd
import os

def cargar_datos():

    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_archivo = os.path.join(
        directorio_actual,
        "..",
        "data",
        "ventas.xlsx"
    )

    df = pd.read_excel(ruta_archivo)

    return df


def validar_datos(df):

    print("\n===== TIPOS DE DATOS =====")
    print(df.dtypes)

    print("\n===== VALORES NULOS =====")
    print(df.isnull().sum())

    print("\n===== DUPLICADOS =====")
    print(df.duplicated().sum())

    print("\n===== PRIMEROS REGISTROS =====")
    print(df.head())


if __name__ == "__main__":

    df = cargar_datos()
    validar_datos(df)