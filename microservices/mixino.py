# matematicas
import random, math
# el pillow
from PIL import Image, ImageTk
# importar el tinteado
from microservices.tint import tint_image
# un mixino es una criatura marina de las aguas profundas, esta clase representa uno
class mixinosio_mixino:
    def __init__(self, canvas, x, y, image_path, size=5, is_player=False, color="#ff0000"):
        self.canvas = canvas
        # sprite principal

        self.color = color  # color del mixino

        base_img = Image.open(image_path).convert("RGBA")
        self.original_img = tint_image(base_img, self.color)
        self.tk_img = ImageTk.PhotoImage(self.original_img)
        self.current_img = self.tk_img
        self.sprite = canvas.create_image(x, y, image=self.tk_img)

        self.angle = 0
        self.is_player = is_player
        self.size = size

        self.pos_x = x
        self.pos_y = y

        # --- cuerpo con bolas ---
        self.num_bolas = int(size/1.5)
        self.bolas = []
        self.bolas_imgs = []

        body3_img = Image.open("svgs/body3.png").convert("RGBA")
        self.body3_img = tint_image(body3_img, self.color)

        for i in range(self.num_bolas):
            bola_img = ImageTk.PhotoImage(self.body3_img)
            self.bolas_imgs.append(bola_img)
            bola = canvas.create_image(x, y, image=bola_img)
            self.bolas.append(bola)

        # historial de posiciones para suavizar movimiento
        self.trail = []
    def look_at(self, mx, my):
        px, py = self.canvas.coords(self.sprite)
        self.angle = math.degrees(math.atan2(my - py, mx - px))
        rotated = self.original_img.rotate(-self.angle, expand=True).convert("RGBA")
        self.tk_img = ImageTk.PhotoImage(rotated)
        self.current_img = self.tk_img
        self.canvas.itemconfig(self.sprite, image=self.tk_img)
    def update(self):
        # mover sprite principal
        if self.is_player:
            rad = math.radians(self.angle)
            dx = math.cos(rad) * 7
            dy = math.sin(rad) * 7
            self.canvas.move(self.sprite, dx, dy)
        else:
            self.angle += random.choice([-30, -15, 0, 15, 30])
            rad = math.radians(self.angle)
            dx = math.cos(rad) * 7
            dy = math.sin(rad) * 7
            rotated = self.original_img.rotate(-self.angle, expand=True).convert("RGBA")
            self.tk_img = ImageTk.PhotoImage(rotated)
            self.current_img = self.tk_img
            self.canvas.itemconfig(self.sprite, image=self.tk_img)
            self.canvas.move(self.sprite, dx, dy)

        # guardar posición actual en el historial
        px, py = self.canvas.coords(self.sprite)
        self.trail.insert(0, (px, py))
        # limitar tamaño del historial
        if len(self.trail) > self.num_bolas * 5:
            self.trail.pop()
        self.pos_x = px
        self.pos_y = py
        # actualizar bolas con retraso
        for i, bola in enumerate(self.bolas):
            delay = (i+1) * 4  # cada bola sigue con 5 frames de retraso
            if delay < len(self.trail):
                bx, by = self.trail[delay]
                self.canvas.coords(bola, bx, by)
    def add_pellet(self, score_add: int):
        """Incrementa el tamaño y añade bolas si es necesario."""
        self.size += score_add
        self._update_bolas()
    def set_score(self, new_score: int):
        """Fija el tamaño y ajusta bolas."""
        self.size = new_score
        self._update_bolas()
    def destroy(self):
        """Elimina el mixino del canvas y limpia sus referencias."""
        # borrar sprite principal
        self.canvas.delete(self.sprite)

        # borrar todas las bolas
        for bola in self.bolas:
            self.canvas.delete(bola)

        # limpiar listas
        self.bolas.clear()
        self.bolas_imgs.clear()

        # opcional: marcarlo como eliminado
        self.sprite = None
        self.pos_x = None
        self.pos_y = None
    @staticmethod
    def check_collision(player, pellet, threshold=20):
        dx = player.pos_x - pellet.pos_x
        dy = player.pos_y - pellet.pos_y
        dist = (dx**2 + dy**2) ** 0.5
        return dist < threshold
    def _update_bolas(self):
        # calcular cuántas bolas debería tener
        new_num_bolas = int(self.size / 1.5)

        # si hay que añadir más bolas
        while len(self.bolas) < new_num_bolas:
            bola_img = ImageTk.PhotoImage(self.body3_img)
            self.bolas_imgs.append(bola_img)
            bola = self.canvas.create_image(self.pos_x, self.pos_y, image=bola_img)
            self.bolas.append(bola)

        # si hay que quitar bolas (opcional)
        while len(self.bolas) > new_num_bolas:
            bola = self.bolas.pop()
            self.canvas.delete(bola)
            self.bolas_imgs.pop()

        self.num_bolas = new_num_bolas