#!/usr/bin/env python3
"""Genera los MP3 de PRESENZA con Azure Speech a partir de guiones.json.

Uso:
  pip install requests
  export AZURE_SPEECH_KEY=tu_clave
  export AZURE_SPEECH_REGION=westeurope
  python tools/generar_voces.py guiones.json

Crea audio/<es|gl>/<f|m>/<clave>.mp3. Si un archivo ya existe, lo salta.
"""
import json, os, sys, time
from xml.sax.saxutils import escape
import requests

KEY, REGION = os.environ["AZURE_SPEECH_KEY"], os.environ["AZURE_SPEECH_REGION"]
VOICES = {
    ("es", "f"): ("es-ES", "es-ES-ElviraNeural"),
    ("es", "m"): ("es-ES", "es-ES-AlvaroNeural"),
    ("gl", "f"): ("gl-ES", "gl-ES-SabelaNeural"),
    ("gl", "m"): ("gl-ES", "gl-ES-RoiNeural"),
}
URL = f"https://{REGION}.tts.speech.microsoft.com/cognitiveservices/v1"

def ssml(text, loc, voice):
    body = escape(text).replace(". ", '. <break time="600ms"/> ').replace(": ", ': <break time="400ms"/> ')
    return (f"<speak version='1.0' xml:lang='{loc}'><voice name='{voice}'>"
            f"<prosody rate='-18%'>{body}</prosody></voice></speak>")

def main(path):
    scripts = json.load(open(path, encoding="utf-8"))
    for lang, items in scripts.items():
        for g in ("f", "m"):
            loc, voice = VOICES[(lang, g)]
            os.makedirs(f"audio/{lang}/{g}", exist_ok=True)
            for key, text in items.items():
                out = f"audio/{lang}/{g}/{key}.mp3"
                if os.path.exists(out):
                    continue
                r = requests.post(URL, data=ssml(text, loc, voice).encode("utf-8"), headers={
                    "Ocp-Apim-Subscription-Key": KEY,
                    "Content-Type": "application/ssml+xml",
                    "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3",
                    "User-Agent": "presenza"})
                r.raise_for_status()
                open(out, "wb").write(r.content)
                print("ok", out)
                time.sleep(0.3)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "guiones.json")
