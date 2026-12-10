# PRESENZA

App web educativa (castellano / galego) de conciencia corporal: academia, meditación guiada, Kegel, masajes y sesiones en grupo con consentimiento, guiada por ALFA.

Sin dependencias ni build. Sube `index.html` a un repositorio y activa **GitHub Pages** (Settings → Pages → rama `main`, carpeta `/root`).

## Voces y música de calidad (opcional)

La app usa la mejor voz disponible del dispositivo, pero lo más natural es grabar las voces con un servicio neuronal (ElevenLabs, Azure, etc.).

1. En la app, pulsa **Descargar guiones** (`guiones.json`) y genera un MP3 por cada clave.
2. Guárdalos como `audio/es/f/<clave>.mp3`, `audio/es/m/<clave>.mp3`, `audio/gl/f/...` y `audio/gl/m/...` (por ejemplo `audio/es/f/gm-3.mp3`).
3. Para música real, añade `audio/music/ocean.mp3`, `rain.mp3`, `forest.mp3`, `bowl.mp3` o `handpan.mp3` (con licencia).

Si un archivo no existe, la app usa la voz del sistema o el sonido sintetizado.
