import pandas as pd
import os

# Cargar los datos desde Excel
def cargar_datos():
    try:
        # 1. Obtener la ruta absoluta de la carpeta donde está este script (scr)
        directorio_actual = os.path.dirname(os.path.abspath(__file__))
        
        # 2. Construir la ruta subiendo un nivel (..) y entrando a 'data'
        # Esto evita errores de "File Not Found" en Linux
        ruta_archivo = os.path.join(directorio_actual, "..", "data", "ventas.xlsx")
        
        # 3. Leer el archivo de Excel
        df = pd.read_excel(ruta_archivo)

        # 4. Mostrar los primeros registros
        print("\n" + "="*30)
        print("REGISTROS DEL EXCEL")
        print("="*30)
        print(df.head())

        # 5. Mostrar información técnica de las columnas
        print("\n" + "="*30)
        print("INFORMACIÓN DE LOS DATOS")
        print("="*30)
        df.info()

        return df

    except FileNotFoundError:
        print(f"\n❌ Error: No se encontró el archivo en la ruta:\n{ruta_archivo}")
        print("Asegúrate de que la carpeta 'data' y el archivo 'ventas.xlsx' existan.")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")

# Esta parte es CRUCIAL para que el código se ejecute al darle al botón de Play
if __name__ == "__main__":
    cargar_datos()
