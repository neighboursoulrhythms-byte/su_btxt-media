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

## Series y formatos aprobados (2/12)
- **Discos de la semana** (viernes): Diego a cámara o manos + voz, 3 novedades, tienda distinta cada semana. Sin avatar IA (descartado por Diego el 2/12).
- **Cumple X años**: aniversario de disco, sello o club con historia y dato propio.
- **Samples (WhoSampled)**: «De este sample salieron…», «¿Sabías que este sample está en…?», «Los 10 samples más usados». Datos de WhoSampled con fecha de consulta, verificados en Discogs.
- **Blueprints**: anatomía de sellos, artistas, garitos, ciudades y máquinas (estilo plano técnico).
- «El árbol» de géneros: descartado por demasiado nicho.
- Mezcla de formatos: no todo carruseles. Carrusel para lo que se guarda, reel para alcance, imagen única con texto para noticias con buena foto o una cita.
- Informe de referencia: https://claude.ai/artifact/Q8NpwgFjuVwrUGXQMhoXp5

## 14/12 · Cambios de Diego
- Leer PLAYBOOK.md (reglas de rendimiento y estilo) antes de proponer o publicar.
- Publicación automática, sin pedir OK. 1 post de feed al día, 3-4 reels a la semana.
- Metricool desconectado desde el 9/12: se publica con Windsor (solo Instagram). Windsor publica al momento (no programa): usar recordatorios programados a la hora de cada post.
- Banco de imágenes (14/12, 23:30): Diego activó «Cualquier sitio web» en claude.ai → Ajustes → Capacidades → Sitios web permitidos. La shell ya descarga fotos de prensa (probado: images.ra.co y static.ra.co dan JPEG reales; discogs, wikimedia y mixmag responden). Usar User-Agent de navegador; Wikimedia pide un User-Agent propio con contacto. Guardar las fotos de prensa en su_btxt-banco/prensa/ o en la carpeta del post, con su crédito en un .txt al lado.

## 15/12 · Formato que acepta la API
- Windsor/Instagram solo acepta imágenes entre 4:5 y 1.91:1. El 3:4 (1080×1440) del PLAYBOOK se rechaza: renderizar fotos y carruseles a 1080×1350 (4:5), que es lo más vertical que admite.

## 28/12 · Metricool reconectado
- Diego reconectó Metricool el 28/12 (blogId 950411, Instagram su_btxt + página de Facebook). Vuelve a ser la vía normal: createScheduledPost en instagram + facebook. Reels de lunes y viernes con autoPublish false (le llega a la app de Metricool con vídeo y copy cargados); además se le manda el .mp4 por el chat. Windsor queda de respaldo.
- Vídeo: no hay en el banco metraje libre de clubs que no sean elrow ni archivo de artistas. Hasta tener una fuente de vídeo con licencia, los reels se hacen con imágenes en movimiento (cámara, vinilo girando, luz a tempo, flyers que entran) y se pide a salas y promotoras su vídeo de prensa.
