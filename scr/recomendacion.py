import pandas as pd
import os
import sys

# 🔧 Para importar módulos locales
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from procesamiento import limpiar_datos
from model_ML import entrenar_modelo


# =========================
# FUNCIÓN DE RECOMENDACIÓN
# =========================

def recomendar(cliente, modelo, matriz, le, df, top_n=3):
    if cliente not in matriz.index:
        return ["❌ Cliente no existe"]

    recomendaciones_finales = []

    # =========================
    # 🔎 PRODUCTO FAVORITO
    # =========================
    compras_cliente = df[df["Cliente"] == cliente]

    producto_favorito = (
        compras_cliente.groupby("Producto")["Cantidad"]
        .sum()
        .sort_values(ascending=False)
        .index[0]
    )

    recomendaciones_finales.append(f"🔎 Producto favorito: {producto_favorito}")

    # =========================
    # 💰 ESTRATEGIA COMERCIAL
    # =========================
    if "Taladro" in producto_favorito:
        recomendaciones_finales.append("🎁 Regalar kit de brocas")
        recomendaciones_finales.append("💸 Descuento en herramientas eléctricas")
        recomendaciones_finales.append("📦 Combo: Taladro + accesorios")

    elif "Martillo" in producto_favorito:
        recomendaciones_finales.append("🎁 Regalar clavos o guantes")
        recomendaciones_finales.append("💸 Descuento en herramientas manuales")

    elif "Laptop" in producto_favorito:
        recomendaciones_finales.append("🎁 Regalar mouse o funda")
        recomendaciones_finales.append("💸 Descuento en accesorios")

    else:
        recomendaciones_finales.append(f"💸 Descuento en {producto_favorito}")
        recomendaciones_finales.append("📦 Promoción en productos relacionados")

    # =========================
    # 🤖 RECOMENDACIÓN ML
    # =========================
    vector = matriz.loc[cliente].values.reshape(1, -1)

    _, indices = modelo.kneighbors(vector, n_neighbors=top_n + 1)

    clientes_similares = matriz.index[indices.flatten()[1:]]

    recomendaciones_ml = (
        matriz.loc[clientes_similares]
        .mean()
        .sort_values(ascending=False)
    )

    productos_ml = le.inverse_transform(recomendaciones_ml.index.astype(int))

    recomendaciones_finales.append("🤖 Basado en clientes similares:")

    for prod in productos_ml[:top_n]:
        recomendaciones_finales.append(f"🛒 {prod}")

    return recomendaciones_finales


# =========================
# PRUEBA LOCAL
# =========================

if __name__ == "__main__":
    import pandas as pd
    import os
    import sys

    sys.path.append(os.path.dirname(os.path.abspath(__file__)))

    from procesamiento import limpiar_datos
    from model_ML import entrenar_modelo

    ruta = os.path.join(os.path.dirname(__file__), "..", "data", "ventas.xlsx")

    df = pd.read_excel(ruta)
    df = limpiar_datos(df)

    modelo, matriz, le = entrenar_modelo(df)

    cliente = matriz.index[0]

    print(f"\n👤 Cliente: {cliente}")
    recs = recomendar(cliente, modelo, matriz, le, df)

    print("\n🛒 Recomendaciones:")
    for r in recs:
        print("-", r)