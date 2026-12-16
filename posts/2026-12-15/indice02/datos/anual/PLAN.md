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

## 15/12 10:35 · estado
- Reintento con Firecrawl: HTTP 402 otra vez («out of credits»). Los créditos diarios vuelven el 16/12 hacia las 10:20 (Madrid) y ni siquiera llegaron para un lote de 20 páginas (100 créditos reservados): el barrido anual (244 páginas, ~1.220 créditos) no cabe en el cupo diario.
- La consulta directa a RA desde la shell la bloqueó auto mode (15/12 08:00).
- Páginas hechas: solo Madrid p2. Faltan Madrid p1 y p3-87 y Barcelona p1-157.

## Plan B para el miércoles 16/12 (necesita decisión de Diego)
1. Diego recarga créditos de Firecrawl (o amplía el plan) → barrido completo el miércoles por la mañana, Índice a las 19:30.
2. Diego permite la consulta directa a RA desde la shell → mismo barrido sin Firecrawl.
3. Si no hay nada de lo anterior: Índice de la semana con un periodo que quepa en los créditos del día (p. ej. diciembre completo en Madrid y Barcelona, ~10-12 páginas por ciudad), declarado en «Cómo lo hemos medido». Nunca presentarlo como «todo 2026».
- No se publica la versión del finde 18-20/12 (Diego, 15/12 00:20).

## 15/12 10:40 UTC · avance (sesión en vivo)
- Hechas Madrid p1–p6 (300 de 4.325). raw/mad_b1.tsv (TSV: city,page,id,date,start,cost,attending,venue,festival,status,title) + ra_2026.tsv (p2).
- Créditos agotados otra vez tras 25 créditos: la cuota diaria no da para 245 páginas (~1.220 créditos). Recarga ~09:20 UTC.
- Extraer: la respuesta grande queda en workspace -> firecrawl bash con jq -r ... @tsv; si la salida es grande se guarda en tool-results; si es pequeña, grab.py la saca del transcript.

## 16/12 11:35 Madrid
- Sin respuesta de Diego a las 3 opciones. La rutina de la mañana publicó en cola (19:30) un Índice Nº 02 acotado y declarado: Nochevieja 2026 y 2025 vs finde normal (posts/2026-12-16/indice02_nochevieja/). Revisado: no se vende como «todo 2026», método explicado, closer D.
- El barrido anual queda aparcado como Índice de cierre (Nº 10 «resumen del año») si Diego recarga créditos o autoriza consulta directa.
