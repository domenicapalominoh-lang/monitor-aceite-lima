"""Limpia los archivos del BCRP y los une con el precio de la botella (INEI).

Uso, desde la carpeta del repositorio:  python scripts/unir_datos.py
"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
# {"Ene": 1, "Feb": 2, ...}
MESES = {m: i for i, m in enumerate(
    "Ene Feb Mar Abr May Jun Jul Ago Sep Oct Nov Dic".split(), start=1)}
DENSIDAD = 0.92  # kg por litro, valor aproximado para aceite de soya


def leer_bcrp(archivo, columna, decimales):
    """El BCRP escribe las fechas como 'Ene18' y los datos faltantes como 'n.d.'."""
    # Las dos primeras líneas son títulos, no datos
    d = pd.read_csv(DATA / "original" / archivo, skiprows=2, header=None,
                    names=["mes", columna], na_values="n.d.", encoding="latin-1").dropna()
    # "Ene18" -> "2018-01-01"
    d["fecha"] = [f"20{m[3:]}-{MESES[m[:3]]:02d}-01" for m in d["mes"]]
    return d.set_index("fecha")[columna].round(decimales)


# 1. Limpiar cada serie del BCRP y guardarla
soya = leer_bcrp("bcrp_soya_PN01664XM.csv", "usd_por_tonelada", 2)
dolar = leer_bcrp("bcrp_tipo_cambio_PN01207PM.csv", "soles_por_dolar", 4)
soya.to_csv(DATA / "soya.csv")
dolar.to_csv(DATA / "tipo_cambio.csv")

# 2. Unir las tres series: pandas las alinea por fecha (sin precio de botella antes de 2020)
botella = pd.read_csv(DATA / "aceite_lima.csv", index_col="fecha")["precio_soles"]
datos = pd.DataFrame({"soya_usd_t": soya, "soles_por_dolar": dolar, "botella_soles_l": botella})
# 3. Pasar la soya a soles por litro: US$/t -> S/ por t -> S/ por kg -> S/ por litro
datos["soya_soles_t"] =(datos.soya_usd_t * datos.soles_por_dolar).round(2)
datos["soya_soles_l"] = (datos.soya_soles_t / 1000 * DENSIDAD).round(2)
datos.to_csv(DATA / "datos_unidos.csv")
print(f"{len(datos)} meses, {datos.botella_soles_l.notna().sum()} con precio de la botella")
