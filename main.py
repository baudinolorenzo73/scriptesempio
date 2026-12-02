# main.py - generato da Crea APK (modo Kivy) · by Lollo ®2026
# Buildozer avvia sempre main.py: questo file lancia il tuo script_esempio.py.
import os
import runpy
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
for cartella in (BASE, os.path.join(BASE, "")):
    if cartella not in sys.path:
        sys.path.insert(0, cartella)
runpy.run_path(os.path.join(BASE, "script_esempio.py"), run_name="__main__")
