# Cómo se arma la promo de FlareBelt

Todo se genera desde esta carpeta. La plantilla (`template.html`) lleva marcas `%%…%%` que `build.py` reemplaza con las
imágenes, el logo y las fuentes (en base64), y escribe `../flarebelt-promo.html` (un solo archivo).

1. **HTML:** `FLAREBELT=/ruta/al/repo/FlareBelt python3 build.py` (necesita Pillow y las capturas de `design/capturas/`).
2. **Música:** `python3 music.py musica.wav` (numpy; 53 s, sintetizada, sin samples de nadie).
3. **Video:** `node rec.js <es|en> <0|1> salida.mp4 musica.wav` (Playwright + ffmpeg). `1` = vertical 1080×1920, `0` = horizontal 1920×1080. 30 cuadros por segundo.

Para mirarla en el navegador: `?lang=es|en`, `?v=1` (vertical), `?t=12` (salta a un segundo), Espacio pausa, ←/→ saltan 2 s.
Los MP4 **no** se guardan en el repo (pesan); se regeneran con los pasos de arriba.
