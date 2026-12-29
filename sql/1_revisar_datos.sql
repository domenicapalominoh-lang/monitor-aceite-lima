-- ¿Hay meses repetidos o faltantes en el precio de la botella?
-- Si todo está bien: filas = meses_distintos = meses_esperados.
-- meses_esperados = años de diferencia * 12 + meses de diferencia + 1 (para contar el primer mes).
SELECT COUNT(*)              AS filas,
       COUNT(DISTINCT fecha) AS meses_distintos,
       (strftime('%Y', MAX(fecha)) - strftime('%Y', MIN(fecha))) * 12
     + (strftime('%m', MAX(fecha)) - strftime('%m', MIN(fecha))) + 1 AS meses_esperados
FROM botella;
