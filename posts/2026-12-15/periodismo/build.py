import sys; sys.path.insert(0, "/home/claude/media/engine")
import kit, notes
kit.W, kit.H = 1080, 1350; notes.W, notes.H = 1080, 1350  # la API de Instagram no acepta 3:4 (mín. 4:5)
from PIL import ImageDraw
CR = "Foto: Fernando Beat / PAM"

kit.t1("fotos/pam_sala.jpg", "s1.jpg", "Escribir sobre un disco se cobra a *20 euros.*\nCuando se cobra.",
       kicker="La tarifa más repetida, según 115 periodistas musicales", tagtxt="ESPAÑA", cred=CR, focus=(0.55, 0.5), size=66)

notes.note("s2.jpg", "Muchas críticas se escriben *gratis.*",
  "Lo cuentan los propios periodistas en un estudio que la asociación PAM presentó el 9 de diciembre en el Ministerio de Cultura.\n"
  "De los 48 que dijeron cuánto les pagan por una crítica de disco, la cuarta parte no cobró nada. Y 31 reconocen que hacen críticas de conciertos sin cobrar.", seed=3)

im = kit.shade(kit.grain(kit.warm(kit.fit("fotos/pam_pantalla.jpg", (kit.W, kit.H), (0.62, 0.5)))), bottom=0.62, bk=0.97)
d = ImageDraw.Draw(im); kit.wordmark(d)
kit.headline(im, 56, kit.H - 330, "Solo una minoría vive del periodismo *musical.*", 72)
d = ImageDraw.Draw(im)
notes._para(d, 58, kit.H - 300, "Apenas el 26 % no necesita otro trabajo. La mayoría lo combina con clases, comunicación o gestión cultural, y seis de cada diez han pensado en serio en dejarlo.", kit.F("uim", 36), (238, 234, 224), kit.W - 130, 50)
kit.credit(d, CR); im.save("s3.jpg", quality=93)

notes.note("s4.jpg", "Para hablar con un artista, mejor llevarse bien con su *discográfica.*",
  "Siete de cada diez periodistas creen que llegar a un artista depende de tener buena relación con su sello o su agencia de comunicación.\n"
  "Y más de la mitad reconoce que los discos nuevos, las giras y los festivales deciden buena parte de lo que publica.", seed=5)

notes.note("s5.jpg", "Cuando escribir de música se paga como un pasatiempo, solo escribe quien se lo puede *permitir.*",
  "Y se nota en qué discos se reseñan, qué escenas se cuentan y cuáles se quedan sin nadie que vaya a verlas.", seed=7, size=68)

notes.closer("s6.jpg")
