# importar el os
import os
# importar winsound
import winsound
# threads
import threading
class mixinosio_sound:
    @staticmethod
    def play_sound(sound, filepath):
        fold = os.path.dirname(os.path.abspath(filepath))
        path = os.path.join(fold, sound)
        winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)

    @staticmethod
    def play_loop(sound, filepath):
        fold = os.path.dirname(os.path.abspath(filepath))
        path = os.path.join(fold, sound)
        winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)