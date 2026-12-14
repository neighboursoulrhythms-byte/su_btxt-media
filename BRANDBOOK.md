# su_btxt — Brand book (v1 · 30/11/2026)

> «Música entre líneas». Lo que pasa en la música electrónica, el club y sus alrededores, contado por gente que sale, compra discos y lee la letra pequeña.

## 1. Posicionamiento
- **Qué somos:** un medio de Instagram de cultura musical, con base en España y mirada internacional. Underground y electrónica sobre todo, con espacio para jazz, soul, disco y edits.
- **Contra quién nos definimos:** no somos un agregador de notas de prensa ni un medio de festivales comerciales. Tampoco un fanzine ilegible.
- **Promesa:** si sale en su_btxt, está bien contado, verificado y elegido por alguien con criterio.
- **Mezcla:** 60-65 % España durante diciembre de 2026; el resto, internacional filtrado.
- **Conflicto de interés:** elrow, Code y Monegros solo cuando sean noticia de verdad, nunca como relleno, y nunca más de 1 de cada 10 posts.

## 2. A quién hablamos
Gente de 22 a 40 años que sale de club, sigue sellos, va a festivales grandes y pequeños, y está harta del contenido de relleno. Saben de música; no hay que explicarles qué es un b2b.

## 3. Voz
**Como suena:** un amigo periodista que sabe mucho y no presume. Informa primero; la opinión va después, corta y con gracia.

| Sí | No |
|---|---|
| Frases cortas. Alguna sin verbo. | Párrafos largos y simétricos. |
| Ganchos que suenan a conversación: «Por fin:», «Ojo a esto», «Lo pedíais». | Titulares de nota de prensa: «X anuncia su nueva edición». |
| Un dato concreto en la primera línea: fecha, cifra, nombre. | Vaguedades: «un evento único», «una experiencia inolvidable». |
| Opinión ligera y honesta: «Ya tocaba», «Ve con tapones». | Superlativos sin base: «el mejor», «imprescindible», «histórico». |
| Humor seco y algo canalla. | Chistes forzados o memes viejos. |
| @handles dentro de la frase. | Invitaciones de colaboración (prohibidas). |
| Bilingüe estilo HIGHXTAR: 🇪🇸/ … y 🇬🇧/ … | Bloques «EN ↓» ni traducción entera. |

### Clichés y señales de texto hecho por IA (prohibidos)
Ni en copys ni en las piezas:
- **Vocabulario:** sumérgete, adéntrate, viaje sonoro, experiencia inmersiva, vibrante, imprescindible, no te lo puedes perder, prepárate, en un mundo donde, sin lugar a dudas, cabe destacar, mágico, épico.
- **Estructura:** tríos simétricos («música, arte y cultura»), guiones largos (—), listas con viñetas en el copy, preguntas de engagement al final («¿Y tú qué opinas?»).
- **Emojis:** más de 2 por copy, o en cada línea.
- **Hashtags:** más de 3 (usar #subtxt + 1-2).
- **Cierres:** frases de cierre que resumen lo ya dicho.

## 4. Territorios de contenido
1. **Noticia (T1):** anuncios, carteles, discos, cierres de clubs. Siempre con ángulo propio.
2. **Crónica / dump (T2):** galerías de fotos o vídeo de noches y festivales. Casi sin texto.
3. **Conversación / meme (T3):** lo que se está comentando: memes de club, polémicas, frases virales. Sale del Culture Radar. Humor de dentro, nunca de burla a personas concretas.
4. **Radar / listas (T4):** LA AGENDA del jueves, «6 nombres que…», discos, clubs.
5. **Reels:** vídeo propio o de prensa, con un gancho en los primeros 2 segundos, subtítulos quemados y el titular de la portada en el primer plano.
6. **Archivo:** historia de la música (TR-808, discos clave). Uno a la semana como mucho.

## 5. Identidad visual — kit (`engine/kit.py`)
Constantes en todas las piezas:
- **Wordmark:** «su_btxt» arriba a la izquierda, con el guion bajo en **lima #D4FF3A**.
- **Color:** lima como único acento, en el marcador detrás de 1-3 palabras clave del titular y en el guion bajo. Base negra y blanca.
- **Tipografía:** titulares en **Bricolage Grotesque 800**, en minúscula normal; textos de interfaz en Inter.
- **Imagen:** foto o vídeo a sangre, con grano suave. La foto manda.
- **Look de la casa (opción B, elegida por Diego el 30/11):** todo en color. La firma es el wordmark, el marcador lima en el titular y el negro de fondo en el radar.
- **Fondo:** negro en T4. Blanco solo en la franja del meme.

Plantillas:
- **T1 Portada:** foto a sangre, titular abajo con marcador lima y etiqueta negra arriba a la derecha (ESPAÑA, DISCO, CLUB…).
- **T2 Dump:** primera foto con titular corto; el resto, fotos limpias con crédito.
- **T3 Meme:** formato clásico de meme, con franja blanca arriba, texto negro en minúscula y la foto en color debajo. La marca su_btxt va pequeña, abajo a la derecha. El humor es canalla pero con respeto: sin drogas, sin burlas a personas reales y sin usar fotos de artistas concretos para hacer chiste de ellos.
- **T4 Radar:** fondo negro, foto en color y titular fino numerado («01. …»). Lleva una caja lima con texto negro en mayúsculas, justificado y subrayado, y estrellitas blancas y lima en los márgenes (`engine/v4.py`).

Alternar en el feed: nunca dos posts seguidos con la misma plantilla.

## 6. Cadencia (obligatoria)
- **Feed:** 2-3 posts al día, en dos franjas: 12:30-14:00 y 19:00-21:00.
- **Stories:** 3-4 al día, programadas en Metricool como STORY, con `kit.story()` a 1080×1920: aviso de post nuevo, meme o vídeo, adelanto de LA AGENDA y archivo.
- **Reels:** mínimo 3 a la semana.
- **Mezcla semanal orientativa:** 6 noticias, 3 dumps o reels, 3 piezas de conversación o meme, 2 radares (uno es LA AGENDA del jueves) y 1 archivo.
- **Publicación:** por Metricool, en Instagram y Facebook a la vez.

## 7. Reglas que no se rompen
- Todo dato se verifica en fuente primaria antes de publicar. Si no se puede verificar, no se afirma.
- Créditos de foto siempre: «📸 Nombre / @medio».
- Solo se etiquetan handles verificados.
- Nada de engagement falso.
- Diego aprueba antes de publicar.
- Material del banco privado (vídeos y fotos de Diego): se usa con su permiso y nunca se publica crudo.

## 8. Agentes
- **Culture Radar** (diario, 07:30): tendencias, memes y conversaciones emergentes → `radar/AAAA-MM-DD.md`.
- **Brand Guardian:** revisa cada pieza contra este documento antes de proponerla.
- **Creative Sparring:** cuestiona la primera idea, señala clichés y propone dos ángulos alternativos.

## Memes (en pausa, 30/11)
Diego ha aparcado los memes hasta afinarlos. El que más le gustó fue el formato de tarjeta blanca tipo post sobre una foto de club a sangre (memes_aparcados/dj_hell_malasana.jpg). No publicar memes sin su OK expreso.

## Controles editoriales extra (30/11, aprobados por Diego)
1. Razón para seguir: cada pieza responde a «¿por qué seguir a su_btxt y no a RA?», con un ángulo propio, una serie reconocible o un dato que nadie más da.
2. Ganchos: escribir 8-12 primeras líneas en 4 modos (tensión, persona concreta, bucle abierto, dato contraintuitivo) y elegir la mejor.
3. Series fijas sin cara: LA AGENDA (jueves), Lo más caro de Discogs, cartel completo cuando se anuncie un festival.
4. Retención en reels: gancho en el primer segundo y revisión segundo a segundo, cortando donde caiga el interés.
5. Noticias de festival: siempre con el cartel completo o con un enlace al programa. Nunca solo el titular.

## Reglas añadidas 30/11 (Diego)
- Que se entienda a la primera: la fuente o el contexto (p. ej. «Discogs») va en el titular o muy visible en la portada, en todos los posts.
- Portadas de discos y fotos de artistas: las saca Claude directamente de la página del release/artista en Discogs o de la biografía de Resident Advisor (press kits oficiales). No se pregunta a Diego. Verificar siempre que la imagen corresponde al release/artista exacto.
- Sin crédito de foto en esos casos ni en las fotos que pasa Diego si él lo indica.
- Handles: verificarlos en la web oficial o en Wikidata (P2003) antes de etiquetar; si no hay fuente, no se etiqueta.
- VOZ CON ALMA (30/11): nada de fichas informativas. Escribir como alguien que estuvo allí: frases con ritmo, giros de calle, una idea emocional por slide, guiño final. Prohibido: slides de cifras con números gigantes en lima, listas de fechas tipo agenda dentro de un post de noticia, frases tipo "La última: X y Y". El lima solo en 1 palabra del titular. Los datos se meten dentro de frases humanas.

## Reglas de Diego (14/12)
- Sin bandera de España en los copys: el texto en español va sin «🇪🇸/». Se mantiene solo la línea en inglés «🇬🇧/ …».
- Nunca escribir «Imagen(es) de archivo de su_btxt», «no son de X», «no es de esta fiesta» ni nada parecido, ni en el copy ni en la imagen. Esas partes sobran.
- No repetir el mismo garito en dos posts seguidos o cercanos (p. ej. dos de Cadavra el mismo día).
- Textos siempre humanizados y desarrollados; etiquetar artistas y clubs con cuentas verificadas.
- Diego ha pedido publicación automática sin pedir OK (12/12 y 14/12).
