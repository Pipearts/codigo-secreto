# PRESENZA

App web educativa (castellano / galego) de conciencia corporal: academia, meditación guiada, Kegel, masajes y sesiones en grupo con consentimiento, guiada por ALFA.

Sin dependencias ni build. Sube `index.html` a un repositorio y activa **GitHub Pages** (Settings → Pages → rama `main`, carpeta `/root`).

## Voces y música de calidad (opcional)

La app usa la mejor voz del dispositivo (puedes elegirla en «Voz del dispositivo», abajo del todo), pero lo más natural es grabar las voces con un servicio neuronal.

1. En la app, pulsa **Descargar guiones** y guarda `guiones.json` en la raíz del repositorio.
2. Genera los MP3 con `python tools/generar_voces.py guiones.json` (usa Azure Speech; las instrucciones están en el propio script) o con cualquier otro servicio, un MP3 por clave.
3. Los archivos deben quedar así: `audio/es/f/gm-3.mp3`, `audio/es/m/gm-3.mp3`, `audio/gl/f/...`, `audio/gl/m/...` (`f` = voz femenina, `m` = masculina; el nombre es la clave del JSON).
4. Para música real, añade `audio/music/ocean.mp3`, `rain.mp3`, `forest.mp3`, `bowl.mp3` o `handpan.mp3` (con licencia).

Si un archivo no existe, la app usa la voz del sistema o el sonido sintetizado. Cada paso tiene una duración fija: una grabación más larga se corta al pasar al siguiente.
