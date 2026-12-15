import sys; sys.path.insert(0, "/home/claude/media/engine")
import kit, notes
kit.W, kit.H = 1080, 1350; notes.W, notes.H = 1080, 1350  # la API de Instagram no acepta 3:4 (mín. 4:5)
from PIL import ImageDraw
CR = "Foto: Fernando Beat / PAM"

# 1 portada: foto real, titular en el tercio inferior
kit.t1("fotos/pam_sala.jpg", "s1.jpg", "Una crítica\nde disco: *20 euros.*\nSi se cobra.",
       kicker="Encuesta a 115 periodistas musicales", tagtxt="ESPAÑA", cred=CR, focus=(0.55, 0.5), size=68)

notes.note("s2.jpg", "Una de cada cuatro, *gratis.*",
  "De los 48 periodistas que dijeron cuánto les pagaron por una crítica de disco, una cuarta parte no cobró nada.\n"
  "La tarifa que más se repite es de 20 euros por texto. En las críticas de conciertos, 31 personas dicen que trabajan sin cobrar.", seed=3)

# 3 foto + texto
im = kit.shade(kit.grain(kit.warm(kit.fit("fotos/pam_pantalla.jpg", (kit.W, kit.H), (0.62, 0.5)))), bottom=0.62, bk=0.97)
d = ImageDraw.Draw(im); kit.wordmark(d)
top = kit.headline(im, 56, kit.H - 330, "Solo uno de cada cuatro vive *entero* de esto.", 74)
d = ImageDraw.Draw(im)
notes._para(d, 58, kit.H - 300, "La mayoría lo compagina con otros trabajos: clases, comunicación, gestión cultural. Y el 60 % ha pensado en serio en dejarlo.", kit.F("uim", 36), (238, 234, 224), kit.W - 130, 50)
kit.credit(d, CR); im.save("s3.jpg", quality=93)

notes.note("s4.jpg", "Lo que lees también tiene *calendario.*",
  "El 70 % cree que llegar a un artista depende de llevarse bien con su agencia o su sello.\n"
  "Más de la mitad reconoce que los discos nuevos, las giras y los festivales marcan buena parte de lo que publica.", seed=5)

notes.note("s5.jpg", "Un oficio que se paga como una afición acaba escrito por quien se lo puede *permitir.*",
  "Y eso se nota en qué discos se reseñan, qué escenas se cuentan y cuáles se quedan sin nadie que las mire.", seed=7, size=70)

notes.closer("s6.jpg")
