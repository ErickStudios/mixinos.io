# los sonidos
from microservices.sound import mixinosio_sound
# importar los mixinos
from microservices.mixino import mixinosio_mixino
# importar pellets
from microservices.pellet import mixinosio_pellet
# importar los colores
from microservices.modular.colors import colors as colores

# importar tkinder
import tkinter as tk
# importar otros
import random, math, os
# importar pillow
from PIL import Image, ImageTk

# los arboles
from threading import Thread
# el tiempo
from time import sleep

# sala publica
class mixinoio_room:
    # inicializa la sala
    def __init__(self, owner: (int | None) = None, file=None):
        # el archivo
        self.file = file

        # si el cliente muere cerrar servidor
        self.on_dead_client_close_server = False
        
        # si no hay dueño, el jugador que creo la sala es el dueño
        if not owner: self.on_dead_client_close_server = True

        # setear dueño
        self.owner = owner

        # ventana y canvas
        self.ventana = tk.Toplevel()
        self.ventana.title("Public Room")
        self.canvas = tk.Canvas(self.ventana, width=640, height=450, bg="#001b12")
        self.canvas.pack()

        # el directorio base
        base_dir = os.path.dirname(file)
        # la carpeta del programa
        self.png_path = os.path.join(base_dir, "svgs", "body2.png")

        # jugador
        self.player = mixinosio_mixino(self.canvas, 250, 250, self.png_path, is_player=True)

        # enemigos
        self.enemigos = []
        for _ in range(5):
            # crear el bot
            enemigo = mixinosio_mixino(self.canvas,random.randint(50, 450),random.randint(50, 450),self.png_path,is_player=False,size=random.randint(5, 500),color=random.choice(colores))
            # añadir el bot
            self.enemigos.append(enemigo)

            # se ha unido
            mixinosio_sound.play_sound("join.wav", file)

        # pellets
        self.pellets = []
        # crearlos
        for _ in range(400): self.add_pellet()

        # mundo de 2000x2000
        self.canvas.config(scrollregion=(0, 0, 2000, 2000))

        # binds
        self.ventana.bind("<Key>", self.mover)
        self.ventana.bind("<Motion>", self.mirar_mouse)

        # hilo de pellets
        Thread(target=self.pellet_autoadd, daemon=True).start()

        mixinosio_sound.play_sound("join.wav", file)
        self.game_loop()
    # mueve la serpiente
    def mover(self, event):
        # izquierda
        if event.keysym == "Left": self.player.angle -= 15
        # derecha
        elif event.keysym == "Right": self.player.angle += 15

        # rotacion
        rotated = self.player.original_img.rotate(-self.player.angle, expand=True).convert("RGBA")
        # la imagen
        self.player.tk_img = ImageTk.PhotoImage(rotated)

        # la imagen actual
        self.player.current_img = self.player.tk_img
        # el itemconfig
        self.canvas.itemconfig(self.player.sprite, image=self.player.tk_img)
    # mira el mouse
    def mirar_mouse(self, event):
        # lo mira
        self.player.look_at(event.x, event.y)
    # añadir pellet
    def add_pellet(self):
        # posiciones
        x, y = random.randint(50, 2000), random.randint(50, 2000)
        # pellet
        pellet = mixinosio_pellet(self.canvas, x, y, "svgs/body3.png", color=random.choice(colores))
        # añadirlo
        self.pellets.append(pellet)
    # autoañadidor
    def pellet_autoadd(self):
        # el loop
        while True:
            # añadir
            for _ in range(20): self.add_pellet()
            # pausa
            sleep(5)
    # si cruza los limites
    def bounds(self, mixino: mixinosio_mixino, world_w=2000, world_h=2000):
        # posiciones
        x, y = mixino.pos_x, mixino.pos_y
        # retornarlo
        return x < 0 or y < 0 or x > world_w or y > world_h
    # si cruza un bot los limites
    def check_bounds(self, mixino: mixinosio_mixino, index: int, world_w=2000, world_h=2000):
        # posiciones
        x, y = mixino.pos_x, mixino.pos_y
        # si ha cruzado el borde del mundo
        if x < 0 or y < 0 or x > world_w or y > world_h:
            # crear nuevo con el mismo color
            enemigo = mixinosio_mixino(self.canvas,random.randint(50, 450),random.randint(50, 450),self.png_path,is_player=False,color=mixino.color)
            
            # si es el dueño cerrar servidor
            if not self.on_dead_client_close_server and index == self.owner: self.ventana.destroy()
            
            # bots
            self.enemigos.append(enemigo)
            # destruirlo
            mixino.destroy()

            # se reunio
            mixinosio_sound.play_sound("join.wav", self.file)

            # el index es nada
            self.enemigos[index] = None
    # el loop del juego
    def game_loop(self):
        self.player.update()

        # si el jugador cruza los limites
        if self.bounds(self.player):
            # y es el dueño
            if self.on_dead_client_close_server:
                # cerrar sala
                self.ventana.destroy()
                return
            # si no
            else:
                # guardar antiguo
                old_player = self.player
                # crear nuevo
                self.player = mixinosio_mixino(self.canvas, 250, 250, self.png_path, is_player=True)
                # aparecer
                old_player.destroy()
                # sonar sonido
                mixinosio_sound.play_sound("join.wav", self.file)

        # recorrer los bots
        for index, enemigo in enumerate(self.enemigos):
            # si no es nada
            if enemigo is not None:
                # actualizarlo
                enemigo.update()
                # ver si consume un punto
                for pellet in self.pellets[:]:
                    # checar colision
                    if mixinosio_mixino.check_collision(enemigo, pellet):
                        # añadir pellet
                        enemigo.add_pellet(1)
                        # eliminarlo
                        self.canvas.delete(pellet.sprite)
                        # eliminarlo
                        self.pellets.remove(pellet)
                # checar los limites
                self.check_bounds(enemigo, index)

        # el tamaño
        world_w, world_h = 2000, 2000

        # moverlo al jugador en x
        self.canvas.xview_moveto((self.player.pos_x - 300) / world_w)
        # moverlo al jugador en y
        self.canvas.yview_moveto((self.player.pos_y - 200) / world_h)

        # si consume el jugador un pellet
        for pellet in self.pellets[:]:
            # si la toca
            if mixinosio_mixino.check_collision(self.player, pellet):
                # sonar el sonido de coleccion
                mixinosio_sound.play_sound("collect.wav", self.file)
                # añadirlo
                self.player.add_pellet(1)
                # eliminar el pellet
                self.canvas.delete(pellet.sprite)
                # eliminarlo de los pellets
                self.pellets.remove(pellet)

        # el loop
        self.ventana.after(50, self.game_loop)
