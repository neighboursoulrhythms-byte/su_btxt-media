# Índice Nº 02 anual — barrido RA 1/1/2026–14/12/2026

Objetivo: precio de entrada (cost_display) de TODAS las fiestas listadas en RA en 2026, Madrid vs Barcelona.
Tamaño (consultado 15/12 00:20): Madrid area 41 = 4.325 listados (87 páginas de 50); Barcelona area 20 = 7.836 (157 páginas).

Cómo:
- alexandria_library_read, provider ra-co, capability events/events, options {area_id, date_from:"2026-01-01", date_to:"2026-12-14", page_size:50, page:N}
- 20 calls por petición (~100 créditos). Cada resultado se guarda en tool-results/*.txt -> copiar a raw/ y correr:
  python3 parse.py ra_2026.tsv raw/*.json   (acumula, deduplica por ciudad+id, imprime páginas hechas)
- Páginas hechas: mirar la salida de parse.py (city, page). Madrid p2 hecha.
- Si se acaban los créditos (HTTP 402), parar y seguir cuando se recarguen.

Ojo: la paginación es por orden de fecha; si RA añade/borra listados entre peticiones puede haber solapes o huecos pequeños.
Al final comprobar: filas por ciudad vs total_results; si faltan >2 %, repasar por meses (date_from/date_to mensuales).

Limpieza (igual que el Nº 02 de finde): excluir sin precio, festivales (is_festival), cancelados, no-fiestas, duplicados.
Métrica: mediana del precio de partida (primer número de cost_display; "0"/"Free"/"Gratis" = 0).
Extras con narrativa fin de año: mes a mes, Nochevieja/Año Nuevo 2026 (1/1) vs Nochevieja 2026 (31/12, ya a la venta), top caras.
