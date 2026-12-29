# Monitor del precio del aceite en Lima

**Pregunta:** cuando sube el aceite de soya en el mercado internacional, ¿cuándo y cuánto cambia el precio de la botella de aceite en Lima?

Proyecto en desarrollo.

## Datos

| Archivo | Contenido | Fuente | Periodo |
|---|---|---|---|
| `data/aceite_lima.csv` | Botella de aceite vegetal, soles por litro | INEI, Indicadores de Precios de la Economía | ene. 2020 a nov. 2026 |
| `data/soya.csv` | Aceite de soya, US$ por tonelada | BCRP, serie PN01664XM | ene. 2018 a nov. 2026 |
| `data/tipo_cambio.csv` | Soles por dólar, promedio mensual | BCRP, serie PN01207PM | ene. 2018 a nov. 2026 |
| `data/datos_unidos.csv` | Las tres series juntas y la soya en soles por litro | Cálculo propio | ene. 2018 a nov. 2026 |

`data/original/` guarda los archivos tal como se descargaron del BCRP.

## Cómo ejecutarlo

```
pip install pandas
python scripts/unir_datos.py   # limpia y une los datos
python scripts/crear_base.py   # crea la base monitor.db
```

Las consultas están en `sql/` y se ejecutan sobre `monitor.db`.

## Limitaciones

- La soya es un precio internacional, no el costo real de importar aceite al Perú.
- Para pasar de toneladas a litros se usa una densidad aproximada de 0,92 kg por litro.
- No todo el aceite que se vende en Lima es de soya.
- La variación de diciembre de 2021 a enero de 2022 no es confiable: coincide con un cambio de base del índice del INEI.
