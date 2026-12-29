"""Crea monitor.db (SQLite) con una tabla por fuente.

Uso, desde la carpeta del repositorio:  python scripts/crear_base.py
"""
from pathlib import Path
import sqlite3
import pandas as pd

# Carpeta del repositorio, sin importar desde dónde se ejecute el script
RAIZ = Path(__file__).resolve().parent.parent
# Nombre de la tabla: archivo de origen en data/
TABLAS = {"botella": "aceite_lima.csv", "soya": "soya.csv", "tipo_cambio": "tipo_cambio.csv"}

con = sqlite3.connect(RAIZ / "monitor.db")
for tabla, archivo in TABLAS.items():
    datos = pd.read_csv(RAIZ / "data" / archivo)
    # "replace" rehace la tabla: se puede volver a ejecutar sin duplicar filas
    datos.to_sql(tabla, con, if_exists="replace", index=False)
    print(f"{tabla}: {len(datos)} filas")
con.close()
