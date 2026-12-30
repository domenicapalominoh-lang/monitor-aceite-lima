"""Mide cuántos meses tarda el precio de la soya en reflejarse en la botella.

Compara la variación mensual de la botella con la de la soya de 0 a 12 meses antes
y guarda el gráfico en docs/rezagos.png y la tabla en data/rezagos.csv.

Uso, desde la carpeta del repositorio:  python scripts/rezagos.py
"""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
datos = pd.read_csv(RAIZ / "data" / "datos_unidos.csv", index_col="fecha")

# Se comparan variaciones mensuales, no precios: dos precios que suben a lo largo
# de los años pueden parecer relacionados aunque no lo estén.
soya = datos["soya_soles_t"].pct_change()
botella = datos["botella_soles_l"].pct_change()
botella["2022-01-01"] = None  # cambio de base del INEI: esta variación no es confiable

# shift(mes) baja la soya "mes" filas: con mes=4, julio queda junto a la soya de marzo.
# corr ignora los meses sin dato.
resultado = pd.Series({mes: botella.corr(soya.shift(mes)) for mes in range(13)})
print(resultado.round(2))

# La misma medida sin 2021, para ver si el resultado depende de ese año (la usa Power BI)
sin_2021 = botella[~botella.index.str.startswith("2021")]
tabla = pd.DataFrame({
    "todos": resultado,
    "sin_2021": {mes: sin_2021.corr(soya.shift(mes)) for mes in range(13)},
})
tabla.round(4).to_csv(RAIZ / "data" / "rezagos.csv", index_label="meses")

resultado.plot.bar(color="#C98A1B", rot=0)
plt.title("¿Cuántos meses tarda la soya en llegar a la botella?")
plt.xlabel("Meses de espera")
plt.ylabel("Correlación")
plt.tight_layout()
(RAIZ / "docs").mkdir(exist_ok=True)
plt.savefig(RAIZ / "docs" / "rezagos.png", dpi=150)
