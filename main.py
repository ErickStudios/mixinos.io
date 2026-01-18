# importar los colores
from microservices.modular.colors import colors as colores
# importar las salas
from microservices.room import mixinoio_room as PublicRoom

# importar tkinder
import tkinter as tk
# el random
import random

# abrir sala privada
def open_private_room(): PublicRoom(file=__file__)
# abrir sala publica
def open_public_room(): PublicRoom(owner=random.randint(0, 4), file=__file__)

main_window = tk.Tk()
enter_button = tk.Button(main_window, text="entrar en sala privada", command=open_private_room)
enter_button.pack(pady=10)
enter_public_button = tk.Button(main_window, text="entrar en sala publica", command=open_public_room)
enter_public_button.pack(pady=10)

main_window.mainloop()