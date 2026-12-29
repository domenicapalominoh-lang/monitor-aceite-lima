-- ¿En qué meses subió más la botella?
-- LAG trae el precio del mes anterior para poder comparar.
WITH cambios AS (
    SELECT fecha,
           precio_soles,
           LAG(precio_soles) OVER (ORDER BY fecha) AS mes_anterior
    FROM botella
)
SELECT fecha,
       mes_anterior,
       precio_soles,
       ROUND(100.0 * (precio_soles / mes_anterior - 1), 1) AS variacion_pct
FROM cambios
WHERE mes_anterior IS NOT NULL   -- el primer mes no tiene con qué compararse
  AND fecha <> '2022-01-01'   -- cambio de base del INEI: esta variación no es confiable
ORDER BY variacion_pct DESC
LIMIT 5;
