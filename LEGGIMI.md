# Script Esempio

App Android Kivy compilata con **Crea APK · modo Kivy** (by Lollo ®2026) dal file `script_esempio.py`.
Il codice è compilato direttamente con Buildozer, senza console.

## Struttura
- il tuo codice, intatto, nella cartella principale (file di avvio: `script_esempio.py`)
- `main.py` — è il punto di ingresso che Buildozer richiede (creato per lanciare il tuo file di avvio)
- `buildozer.spec` — configurazione della compilazione
- `.github/workflows/build-apk.yml` — compila l'APK su GitHub a ogni push
- `firma/` — creata al primo giro: chiave che permette gli aggiornamenti. Non cancellarla.

## Come ottenere l'APK
1. Scheda **Actions** → attendi il pallino verde (prima volta 20–40 min).
2. Sezione **Releases** → scarica il file `.apk` e installalo.

Pacchetto: `org.lollo.scriptesempio` · versione 1.3
