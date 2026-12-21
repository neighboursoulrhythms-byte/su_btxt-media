"""su_btxt · música para reels (Diego, 21/12).

Rotación: unos reels con tema real con licencia libre (musica/index.json: CC0 o CC BY de Free Music Archive e
Internet Archive) elegido por encaje con el post, y otros con base propia de engine/techno.py.
- Encaje: techno (Mulero, Berghain, clubs de techno), house, electro/acid, disco, funk, soul, jazz, electronic.
- No repetir pista nunca ni artista en reels cercanos: se apunta en reels/musica_usada.json.
- CC BY exige crédito: va en pequeño en el rótulo final del reel (credito_rotulo). Nunca en el caption. CC0, sin crédito.

    from musica import elegir, mezclar
    pista = elegir("techno", bpm=(125, 140))      # dict del índice
    mezclar("video_mudo.mp4", pista, "salida.mp4")
    pista["credito"]  -> texto para el rótulo final (o None si es CC0)
"""
import json, os, random, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "musica", "index.json")
LOG = os.path.join(ROOT, "reels", "musica_usada.json")
AFINES = {"techno": ["techno", "electro", "electronic"], "house": ["house", "disco", "electronic"], "electro": ["electro", "techno", "electronic"],
          "disco": ["disco", "funk", "house"], "funk": ["funk", "disco", "soul"], "soul": ["soul", "funk", "jazz"], "jazz": ["jazz", "soul", "funk"],
          "electronic": ["electronic", "electro", "techno"]}


def _usada():
    try: return json.load(open(LOG))
    except Exception: return []


def elegir(genero, bpm=None, seed=None):
    pistas = json.load(open(IDX))["pistas"]; usada = _usada()
    ya = {u.get("id") for u in usada}; recientes = {u.get("artist") for u in usada[-6:]}
    r = random.Random(seed)
    for g in AFINES.get(genero, [genero]):
        c = [p for p in pistas if p["genre"] == g and p["id"] not in ya and p["artist"] not in recientes]
        if bpm: c = [p for p in c if bpm[0] <= p["bpm"] <= bpm[1]] or c
        if c:
            c.sort(key=lambda p: -p.get("beat_strength", 0)); top = c[:max(3, len(c) // 3)]
            return r.choice(top)
    raise RuntimeError("sin pistas libres para " + genero)


def mezclar(video, pista, out, apuntar=True, slug=""):
    src = os.path.join(ROOT, pista["excerpt"])
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video], capture_output=True, text=True).stdout)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-stream_loop", "-1", "-i", src, "-map", "0:v", "-map", "1:a",
                    "-af", f"afade=t=out:st={dur - 1.2:.2f}:d=1.2", "-t", f"{dur:.2f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", out], check=True)
    if apuntar:
        u = _usada(); u.append({"id": pista["id"], "artist": pista["artist"], "title": pista["title"], "genre": pista["genre"], "slug": slug, "tipo": "tema_libre"})
        json.dump(u, open(LOG, "w"), ensure_ascii=False, indent=1)
    return out
