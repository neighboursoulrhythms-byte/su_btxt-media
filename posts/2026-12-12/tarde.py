"""12/12 tarde: Basoa BBK Live 2027, YouTube y la música IA, GTA VI y la electrónica."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
import kit, v4
spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note = b1.note
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1212"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt"
def frame(v, t, o):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{v}" -frames:v 1 -q:v 2 "{o}"'); return o

def basoa():
    o = HERE + "/basoa"; os.makedirs(o, exist_ok=True)
    kit.t1(frame("IMG_3950.mp4", 20, TMP + "/ba0.jpg"), o + "/s1.jpg",
           "El BBK Live que nos importa se baila en el *bosque*",
           kicker="Bilbao BBK Live 2027 · Basoa · 8, 9 y 10 de julio", tagtxt="BILBAO", cred=ARCH, size=86)
    v4.layout_a(frame("37f7cbf9-518ecd77-59c7-4891-8415-53813905a9a9.mp4", 8, TMP + "/ba1.jpg"), o + "/s2.jpg",
                "BASOA,\nDÍA A DÍA",
                ["JUEVES 8: BOYS NOIZE, OLOF DREIJER (THE KNIFE), HIROKO YAMAMURA, MIKE SERVITO Y GELA.",
                 "VIERNES 9: ÁNGEL MOLINA, DJ MARIA Y LUCIENT B2B BALDMAN.",
                 "SÁBADO 10: NICOLA CRUZ, NICOLAS LUTZ, UNAI TROTTI Y RACHAEL."],
                credit=ARCH, tsize=96, seed=31)
    v4.layout_b(frame("9a0cdd66-6050fcf1-467c-4655-b4ae-2635152ee2d7.mp4", 4, TMP + "/ba2.jpg"), o + "/s3.jpg",
                "LASAI,\nA MENOS DE 100 BPM",
                ["El rincón lento del festival, comisariado por Waterworks, Elena Barker y Temporary Secretary, un día cada uno.",
                 "babyschön, BELTRANZ, CCL, Elena Barker, Franziska Berns, Julya Karma, Katatonic Silentio, Ludmila di Pasquale, Ma Sha, OK Williams, PLO Man, Rosie Ama, Tom Parada, Toshiki Ohta y X & IVY."],
                credit=ARCH, tsize=84, seed=32)
    note(o + "/s4.jpg", "Y de noche, al club: GORRIA.",
         "Jueves, Six Sex. Viernes, Club Romántico con Dngdngdng b2b Florentino. Sábado, POGO con deBasement y POGO DJs.\n"
         "Faltan nombres por anunciar. El día suelto está a 79 € y el abono a 190 € (más gastos), a precio de promoción hasta el 12 de enero.\n"
         "Fuentes: web del festival, MondoSonoro y Jenesaispop (10/12).", seed=33)

def ia():
    o = HERE + "/ia"; os.makedirs(o, exist_ok=True)
    kit.t1(frame("IMG_4008.mp4", 20, TMP + "/ia0.jpg"), o + "/s1.jpg",
           "YouTube deja de pagar por las canciones hechas solo con *IA*",
           kicker="La semana en que las plataformas le cierran la caja a la música sin músicos", tagtxt="IA", cred=ARCH, size=84)
    note(o + "/s2.jpg", "Si la canción no la ha hecho nadie, no cobra nadie.",
         "YouTube está dejando fuera de los pagos por suscripción los temas hechos íntegramente con IA. Lo contó el 4 de diciembre en su blog oficial.\n"
         "Además, etiqueta las canciones en las que la IA tiene un peso importante y prepara una herramienta para que los artistas detecten copias de su voz y pidan retirarlas.\n"
         "Michael Nash, de Universal Music, lo llamó «un paso muy significativo».", seed=34)
    note(o + "/s3.jpg", "Y TIDAL ya ha empezado a borrar.",
         "Desde el 9 de diciembre retira la música atribuida en exclusiva a IA generativa. Según TIDAL, el 43 % de lo que le enviaron en los últimos 90 días estaba hecho con IA, y el 94 % de eso salía de Suno.\n"
         "Es la misma Suno a la que Carl Craig, Jason Isbell y The Chicks han llevado a los tribunales.\n"
         "Fuentes: blog de YouTube (4/12) y Mixmag España (25/11).", seed=35)

def gta():
    o = HERE + "/gta"; os.makedirs(o, exist_ok=True)
    kit.t1(frame("IMG_4009.mp4", 20, TMP + "/g0.jpg"), o + "/s1.jpg",
           "El número 1 de discos en Estados Unidos es la banda sonora de un *videojuego*",
           kicker="GTA VI · Justice, Overmono, CircoLoco y un Palms Trax escondido", tagtxt="GTA VI", cred=ARCH, size=80)
    note(o + "/s2.jpg", "Justice firma su primera banda sonora.",
         "«Grand Theft Auto VI: The Album» es la primera banda sonora de videojuego que llega al número 1 del Billboard. Tira de él «Flower In a Hurricane», de Justice.\n"
         "El 11 de diciembre los franceses sacaron además su banda sonora instrumental del juego, la primera de su carrera. El juego tiene 22 emisoras de radio y más de 700 canciones con licencia.", seed=36)
    v4.layout_b(frame("54c0b005-ac0ecb37-46e1-4342-b756-4cf992fbd68f.mp4", 20, TMP + "/g2.jpg"), o + "/s3.jpg",
                "LA RADIO\nDE CIRCOLOCO",
                ["La emisora de CircoLoco Records sale en disco en marzo: «Vice City Dreamin'», 26 temas.",
                 "Seth Troxler, Skream & Jackmaster, DJ Tennis, Chloé Caillet & MYD, Michael Bibi & KETTAMA y un remix de DJ Lag y Palms Trax para Rampa."],
                credit=ARCH, tsize=86, seed=37)
    note(o + "/s4.jpg", "Vas a descubrir house en la radio de un coche robado.",
         "Overmono, además, mete cinco temas nuevos en la edición deluxe del disco del juego y firma música para las persecuciones y el menú de pausa.\n"
         "Fuentes: Bandcamp Daily (11/12), DJ Mag (9/12), Mixmag (9/12) y Mixmag España (1/12).", seed=38)

if __name__ == "__main__":
    for f in sys.argv[1:] or ["basoa", "ia", "gta"]: globals()[f]()
    print("ok")
