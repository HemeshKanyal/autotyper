from pynput import keyboard
from pynput.keyboard import Controller, Key
import pyperclip
import time

kb = Controller()

def on_press(key):
    try:
        # Detect RIGHT CTRL
        if key == keyboard.Key.ctrl_r:
            text = pyperclip.paste()

            if not text:
                return

            # small delay so key press doesn't interfere
            time.sleep(0.05)

            for ch in text:
                kb.type(ch)

    except Exception as e:
        print(e)

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
