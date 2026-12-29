"""Crea monitor.db (SQLite) con una tabla por fuente.

Uso, desde la carpeta del repositorio:  python scripts/crear_base.py
"""
from pathlib import Path
import sqlite3
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
TABLAS = {"botella": "aceite_lima.csv", "soya": "soya.csv", "tipo_cambio": "tipo_cambio.csv"}

con = sqlite3.connect(RAIZ / "monitor.db")
for tabla, archivo in TABLAS.items():
    datos = pd.read_csv(RAIZ / "data" / archivo)
    datos.to_sql(tabla, con, if_exists="replace", index=False)
    print(f"{tabla}: {len(datos)} filas")
con.close()
