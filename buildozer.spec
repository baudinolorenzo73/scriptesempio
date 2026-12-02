[app]
# --- Identità dell'app ---
title = Script Esempio
package.name = scriptesempio
package.domain = org.lollo
version = 1.3

# --- Sorgenti ---
# Il tuo codice è nella cartella principale: Buildozer lo compila direttamente
source.dir = .
source.include_exts = atlas,csv,db,gpx,ini,jpeg,jpg,json,kv,png,py,ttf,txt,xml,yaml,yml
source.exclude_dirs = .github, bin, firma, .buildozer, venv

# --- Librerie (python3 e kivy sono obbligatorie) ---
requirements = python3,kivy

# --- Aspetto ---
orientation = portrait
fullscreen = 0

# --- Android ---
# Strumenti fissati (versioni provate insieme): senza questi, Buildozer prende l'ultimo
# python-for-android, che compila per un Python piu nuovo e rompe librerie come requests.
p4a.branch = v2024.01.21
android.api = 33
android.ndk = 25b
# android.permissions = INTERNET
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True
# Tiene i sorgenti .py nell'APK (di default diventerebbero .pyc ottimizzati con -OO,
# che tolgono anche gli assert): il codice gira esattamente come con "python file.py"
android.no-byte-compile-python = True

[buildozer]
log_level = 2
warn_on_root = 1
