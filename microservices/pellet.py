# importar random
import random
# importar pillow
from PIL import Image, ImageTk
# importar el tinteado
from microservices.tint import tint_image
# un pellet es una bola esparcida para aumentar puntaje
class mixinosio_pellet:
    def __init__(self, canvas, x, y, image_path, color="#ffffff"):
        self.canvas = canvas
        # cargar asset original
        original_img = Image.open(image_path).convert("RGBA")
        w, h = original_img.size
        # escalar a la mitad (dos veces más pequeño)
        small_img = tint_image(original_img.resize((w//4, h//4), Image.Resampling.LANCZOS), color)

        # convertir a PhotoImage
        self.tk_img = ImageTk.PhotoImage(small_img)
        # crear sprite en el canvas
        self.sprite = canvas.create_image(x, y, image=self.tk_img)

        # guardar coordenadas
        self.pos_x = x
        self.pos_y = y

