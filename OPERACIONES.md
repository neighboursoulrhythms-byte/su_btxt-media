# su_btxt — Operaciones (lo que necesita saber cualquier sesión que trabaje en el medio)

## Cuentas y herramientas
- Instagram **su_btxt** (Windsor account 17841427426683693) + página de Facebook **Subtxt**.
- **Publicar:** Metricool (blogId 950411), en Instagram y Facebook a la vez, con `createScheduledPost`. Windsor solo como respaldo.
- **Música en reels:** solo con Instagram vinculado a la página de Facebook (pendiente por un bloqueo de Meta). Hasta entonces, Diego la pone a mano con Reemplazar audio.
- **Media pública:** repo `neighboursoulrhythms-byte/su_btxt-media`, rama `media`. Las imágenes se sirven desde `https://raw.githubusercontent.com/neighboursoulrhythms-byte/su_btxt-media/media/<ruta>`.
- **Banco privado** (fotos y vídeos de Diego): repo `neighboursoulrhythms-byte/su_btxt-banco`. Nunca se copia al repo público sin procesar.
- **Registro:** `published.json`. Se consulta antes de publicar cualquier cosa, para no duplicar.

## Flujo diario
1. **07:21 · Culture Radar:** escribe `radar/AAAA-MM-DD.md`.
2. **07:56 · Rutina de contenido:**
   - lee `BRANDBOOK.md`, **`VOZ.md` (obligatorio: voz con alma)**, este archivo y el radar del día;
   - propone 2-3 piezas;
   - pasa cada una por **Creative Sparring** y **Brand Guardian** (que rechaza todo lo que suene a ficha o a IA según `VOZ.md`);
   - portadas y fotos de artistas: cógelas de Discogs o RA sin preguntar, verificadas y sin crédito;
   - renderiza con `engine/kit.py` o `engine/v4.py`;
   - enseña a Diego la pieza en imagen y el copy, y espera su OK.
3. Con el OK, programa en Metricool y lo anota en `published.json`.

## Gusto musical de referencia (para elegir temas, temas de reels y ángulos)
- **Techno:** Jane Fitz, Neel, DJ Nobu, Donato Dozzy, Svreca, Oscar Mulero, Luigi Tozzi, Marco Shuttle, Vril, Giegling, Konstantin y All Possible Worlds (Traumprinz, Metatron, DJ Healer).
- **House, disco y funk:** Motor City Drum Ensemble, Antal, Palms Trax, DJ Harvey, Boo Williams, Glenn Underground, Sadar Bahar, Mark Grusane, Felipe Gordon, Laurent Garnier, Sleep D, Alex Albrecht, Melquiades, John Talabot, Burial, Four Tet y Floating Points.
- **Jazz y otros:** Sun Ra, Coltrane, nuevo jazz londinense, soul, funk y música brasileña, Susumu Yokota, Suso Saiz, MF DOOM y Madlib.
- **Festivales de referencia:** Dekmantel, We Out Here, Paral·lel, Basoa, Sónar, Primavera Sound y Terraforma.

## Secciones fijas
- **LA AGENDA su_btxt:** todos los jueves, eventos underground de Madrid y Barcelona, con jazz y soul incluidos. Plantilla T4 radar. Pensada para monetizarse más adelante.
- **La foto del domingo:** nunca con material de elrow.
