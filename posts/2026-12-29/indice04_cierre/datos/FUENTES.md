# Índice su_btxt Nº 04 · A qué hora acaba la noche · fuentes y método

- Fuente: API GraphQL pública de RA (https://ra.co/graphql), `eventListings` por zona (Madrid 41, Barcelona 20, Valencia 607, Bilbao 612), todas las páginas. Script: `ra_sweep.py`. Consulta: 29/12/2026, 08:00-08:30 hora de Madrid.
- Periodos: 1/10-28/12/2026 (`otono2026.json`), 1/10-28/12/2025 (`otono2025.json`) y 31/12/2026-1/1/2027 (`nochevieja2026.json`).
- Registros 2026: Madrid 1.341, Barcelona 1.910, Valencia 238, Bilbao 25 (3.514). Únicos tras quitar duplicados de fiestas de varios días: 1.296 / 1.821 / 232 / 24.
- Clasificación (`analiza.py`): canceladas (título con «cancel»): 3 / 23 / 1 / 0. Más de 24 h o error de horas: 41 / 41 / 2 / 1. Tardeos y fiestas de día (inicio fuera de 20:00-3:59): 186 / 453 / 47 / 3. Noches de club: 1.066 / 1.304 / 182 / 20 = 2.572.
- Hora de cierre = `endTime` que anuncia el cartel, no la real. Errores de carga posibles (p. ej. City Hall, NALGÓTIKA 20/10, marcada hasta las 23:59 del día siguiente).
- Resultados en `stats.json`; detalle por fiesta en `noches_ra.csv`.
- Nochevieja: noches que empiezan el 31/12 desde las 20:00 o el 1/1 antes de las 4:00: Madrid 20 (9 a las 8:00 o más; 2 hasta las 14:00: Plus One x Studio76 NYE y VEKTOR Warehouse NYE en Sala Muv), Barcelona 41 (5 a las 8:00 o más).
- Fotos: fotos de sala en RA (Specka, berlinClub, The Bassement, Moog), sin crédito de autor disponible; crédito por sala.
- Handles: speckaclub (specka.es), thebassementclub (thebassementclub.com, web que enlaza RA), laboratorio_octogon (laboratorio.octogon.info, web que enlaza RA), moog_barcelona (masimas.com/moog, web que enlaza RA). Lasociaciøn sin web oficial: sin etiqueta.
