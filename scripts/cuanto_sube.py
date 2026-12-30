"""Estima cuánto sube la botella cuando la soya sube 10 %.

Regresión lineal múltiple: explica la variación mensual de la botella con la variación
de la soya en el mismo mes y en cada uno de los 6 anteriores, y suma los 7 efectos.

Uso, desde la carpeta del repositorio:  python scripts/cuanto_sube.py
"""
from pathlib import Path
import pandas as pd
import statsmodels.api as sm

RAIZ = Path(__file__).resolve().parent.parent
datos = pd.read_csv(RAIZ / "data" / "datos_unidos.csv", index_col="fecha")

# Variación mensual en %, no precios
soya = datos["soya_soles_t"].pct_change() * 100
botella = datos["botella_soles_l"].pct_change() * 100
botella["2022-01-01"] = None  # cambio de base del INEI: esta variación no es confiable

# Una columna por mes de espera: hace_0 es la soya del mismo mes; hace_6, la de 6 meses antes
X = pd.DataFrame({f"hace_{m}": soya.shift(m) for m in range(7)})


def efecto(nombre, meses):
    """Imprime el efecto total de la soya usando solo los meses marcados con True."""
    # Botella y soya lado a lado, sin las filas incompletas
    tabla = pd.concat([botella.rename("botella"), X], axis=1).loc[meses].dropna()
    # HAC: el intervalo toma en cuenta que los meses cercanos se parecen entre sí
    modelo = sm.OLS(tabla["botella"], sm.add_constant(tabla[X.columns])).fit(
        cov_type="HAC", cov_kwds={"maxlags": 6})
    # Suma los 7 efectos (1 = incluir); el 0 deja fuera la constante
    suma = modelo.t_test([0] + [1] * 7)
    bajo, alto = suma.conf_int()[0]  # intervalo de confianza de 95 %
    # Los efectos son por cada 1 % que sube la soya; * 10 los pasa a una subida de 10 %
    print(f"{nombre}: {len(tabla)} meses | si la soya sube 10%, la botella sube "
          f"{suma.effect[0] * 10:.1f}% (entre {bajo * 10:.1f}% y {alto * 10:.1f}%) "
          f"| R2 = {modelo.rsquared:.2f}")


# Se repite sin los años de mayor movimiento para ver cuánto depende de ellos el resultado
todos = datos.index >= "2020-01-01"  # antes de 2020 no hay precio de la botella
en_2021 = datos.index.str.startswith("2021")
en_2022 = datos.index.str.startswith("2022")
efecto("Todo", todos)
efecto("Sin 2021", todos & ~en_2021)
efecto("Sin 2021 ni 2022", todos & ~en_2021 & ~en_2022)
