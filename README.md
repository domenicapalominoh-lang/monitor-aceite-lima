# Monitor del precio del aceite en Lima

**Pregunta:** cuando sube el aceite de soya en el mercado internacional, ¿cuándo y cuánto cambia el precio de la botella de aceite en Lima?

![Dashboard del precio del aceite en Lima](docs/dashboard.png)

## Resultados

### ¿Cuándo?

**La botella se mueve unos 4 a 6 meses después que la soya.** La relación es casi nula en el mismo mes (0,09) y llega a su punto más alto con 4 meses de espera (0,45).

![Correlación entre la variación mensual de la botella y la de la soya de 0 a 12 meses antes](docs/rezagos.png)

- **El plazo no es exacto.** El episodio de 2021 pesa mucho: sin ese año, el punto más alto pasa a 5 o 6 meses (0,36 y 0,37).

### ¿Cuánto?

**Si la soya sube 10 %, la botella sube cerca de 4 % en total, entre ese mes y los 6 siguientes. Sin contar 2021, cerca de 2 %.**

| Meses usados | La botella sube | Intervalo de confianza de 95 % | R² |
|---|---|---|---|
| Todos (81) | 4,3 % | 1,9 % a 6,7 % | 0,47 |
| Sin 2021 (69) | 2,0 % | 0,3 % a 3,6 % | 0,29 |
| Sin 2021 ni 2022 (58) | 1,8 % | 0,3 % a 3,3 % | 0,32 |

Es esperable que la botella suba menos que la soya: a precio internacional, la soya equivale en promedio a cerca de 40 % del precio de la botella.

El cálculo es una regresión lineal múltiple de la variación mensual de la botella sobre la de la soya en el mismo mes y en los 6 anteriores.

### El episodio de 2021

- **Las mayores alzas fueron seguidas.** Los cinco mayores aumentos mensuales de la botella ocurrieron de abril a agosto de 2021; el mayor fue en julio (16,6 %).
- **El colchón fue más delgado en mayo de 2021.** El colchón es el precio de la botella menos el precio internacional de la soya, en soles por litro. Bajó de 4,33 en noviembre de 2020 a 2,47 en mayo de 2021.

## Datos

| Archivo | Contenido | Fuente | Periodo |
|---|---|---|---|
| `data/aceite_lima.csv` | Botella de aceite vegetal, soles por litro | INEI, Indicadores de Precios de la Economía | ene. 2020 a nov. 2026 |
| `data/soya.csv` | Aceite de soya, US$ por tonelada | BCRP, serie PN01664XM | ene. 2018 a nov. 2026 |
| `data/tipo_cambio.csv` | Soles por dólar, promedio mensual | BCRP, serie PN01207PM | ene. 2018 a nov. 2026 |
| `data/datos_unidos.csv` | Las tres series juntas y la soya en soles por tonelada y por litro | Cálculo propio | ene. 2018 a nov. 2026 |
| `data/rezagos.csv` | Correlación por meses de espera, con todos los meses y sin 2021 | Cálculo propio | ene. 2020 a nov. 2026 |

`data/original/` guarda los archivos tal como se descargaron del BCRP.

## Cómo ejecutarlo

```
pip install pandas matplotlib statsmodels
python scripts/unir_datos.py   # limpia y une los datos
python scripts/crear_base.py   # crea la base monitor.db
python scripts/rezagos.py      # mide la espera y guarda docs/rezagos.png y data/rezagos.csv
python scripts/cuanto_sube.py  # estima cuánto sube la botella
```

Las consultas se ejecutan sobre `monitor.db`:

| Consulta | Qué responde |
|---|---|
| `sql/1_revisar_datos.sql` | ¿Hay meses repetidos o faltantes en el precio de la botella? |
| `sql/2_variacion_mensual.sql` | ¿En qué meses subió más la botella? |
| `sql/3_colchon.sql` | ¿En qué meses fue más delgado el colchón? |

Se pueden abrir con cualquier programa para SQLite o ejecutar con Python desde la carpeta del repositorio:

```
python -c "import sqlite3, pandas as pd; print(pd.read_sql(open('sql/1_revisar_datos.sql', encoding='utf-8').read(), sqlite3.connect('monitor.db')))"
```

El dashboard se abre con Power BI Desktop desde `powerbi/monitor-aceite.pbip`. La primera vez, cambia el parámetro `Carpeta` por la ruta de `data` en tu computadora y pulsa **Actualizar**.

## Limitaciones

- La soya es un precio internacional, no el costo real de importar aceite al Perú.
- El colchón no es ganancia: también cubre importación, envasado, transporte, impuestos y otros costos.
- Ni la correlación ni la regresión prueban que la soya cause el cambio en la botella.
- El efecto total solo cuenta los primeros 6 meses, y su tamaño depende mucho de incluir 2021.
- Para pasar de toneladas a litros se usa una densidad aproximada de 0,92 kg por litro.
- No todo el aceite que se vende en Lima es de soya.
- La variación de diciembre de 2021 a enero de 2022 no es confiable: coincide con un cambio de base del índice del INEI. Se excluye de los cálculos de variación.
