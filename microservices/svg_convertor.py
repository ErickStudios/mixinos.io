# importarlo
import tkinter as tk
# importarlo
from PIL import Image, ImageTk
# los graficos
import cairosvg
# el convertidor
class mixinosio_svgconvertor:
    # convertir
    @staticmethod
    def convert(svg_path, png_path):
        cairosvg.svg2png(url=svg_path, write_to=png_path)