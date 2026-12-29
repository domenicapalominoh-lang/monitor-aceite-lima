-- ¿En qué meses fue más flaco el colchón?
-- Colchón = precio de la botella - costo de la soya, ambos en soles por litro.
-- No es ganancia: de ahí salen también importación, envasado, transporte e impuestos.
-- JOIN une las tres tablas por fecha; 0.92 es la densidad aproximada (kg por litro).
SELECT b.fecha,
       b.precio_soles                                                   AS botella,
       ROUND(s.usd_por_tonelada * t.soles_por_dolar / 1000 * 0.92, 2)   AS soya,
       ROUND(b.precio_soles
           - s.usd_por_tonelada * t.soles_por_dolar / 1000 * 0.92, 2)   AS colchon
FROM botella b
JOIN soya s        ON s.fecha = b.fecha
JOIN tipo_cambio t ON t.fecha = b.fecha
ORDER BY colchon
LIMIT 8;
