import sys; sys.path.insert(0, "/home/claude/media/engine")
import kit, notes
kit.W, kit.H = 1080, 1350; notes.W, notes.H = 1080, 1350  # la API de Instagram no acepta 3:4 (mín. 4:5)
from PIL import ImageDraw
CR = "Foto: Fernando Beat / PAM"

kit.t1("fotos/pam_sala.jpg", "s1.jpg", "Escribir sobre un disco se cobra a *20 euros.*\nCuando se cobra.",
       kicker="La tarifa más repetida, según 115 periodistas musicales", tagtxt="ESPAÑA", cred=CR, focus=(0.55, 0.5), size=66)

notes.note("s2.jpg", "Uno de cada cuatro, ni *eso.*",
  "Lo cuentan los propios periodistas en el estudio que la asociación PAM presentó el 9 de diciembre en el Ministerio de Cultura.\n"
  "De los 48 que dijeron cuánto les pagan por una crítica de disco, una cuarta parte no cobró nada. Con las de conciertos pasa algo parecido: 31 dicen que las escriben sin cobrar.", seed=3)

im = kit.shade(kit.grain(kit.warm(kit.fit("fotos/pam_pantalla.jpg", (kit.W, kit.H), (0.62, 0.5)))), bottom=0.62, bk=0.97)
d = ImageDraw.Draw(im); kit.wordmark(d)
kit.headline(im, 56, kit.H - 330, "Solo uno de cada cuatro vive de escribir de *música.*", 72)
d = ImageDraw.Draw(im)
notes._para(d, 58, kit.H - 300, "La mayoría tira de clases, de comunicación o de gestión cultural para llegar a fin de mes. Seis de cada diez han pensado en serio en dejarlo.", kit.F("uim", 36), (238, 234, 224), kit.W - 130, 50)
kit.credit(d, CR); im.save("s3.jpg", quality=93)

notes.note("s4.jpg", "Y lo que lees depende de quién te abre la *puerta.*",
  "Siete de cada diez creen que llegar a un artista pasa por llevarse bien con su agencia o su discográfica.\n"
  "Y más de la mitad admite que los lanzamientos, las giras y los festivales le marcan buena parte de lo que publica.", seed=5)

notes.note("s5.jpg", "Cuando escribir de música se paga como un pasatiempo, solo escribe quien se lo puede *permitir.*",
  "Y se nota en qué discos se reseñan, qué escenas se cuentan y cuáles se quedan sin nadie que vaya a verlas.", seed=7, size=68)

notes.closer("s6.jpg")
