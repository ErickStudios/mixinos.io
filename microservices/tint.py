# pinta una imagen
from PIL import Image, ImageTk, ImageOps
# la pinta
def tint_image(img, tint_color="#ff7070", white_replacement="#ffffff"):
    """
    Aplica un tinte a la imagen usando tint_color,
    pero reemplaza los píxeles blancos (0xFFFFFF) por white_replacement.
    """

    # separar alfa
    r, g, b, a = img.split()

    # convertir a escala de grises
    gray = ImageOps.grayscale(img)

    # aplicar tinte general
    tinted = ImageOps.colorize(gray, black="white", white=tint_color)
    tinted.putalpha(a)

    # máscara de píxeles blancos puros
    # detecta donde r,g,b = 255
    white_mask = img.convert("RGB").point(
        lambda p: 255 if p == 255 else 0
    ).convert("L")

    # crear imagen del color de reemplazo
    replacement = Image.new("RGBA", img.size, white_replacement)

    # combinar: donde hay blanco → replacement, donde no → tinted
    result = Image.composite(replacement, tinted, white_mask)


    return result

