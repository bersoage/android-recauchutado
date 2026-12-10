# JustAnotherPlayer

- **Repo:** https://github.com/bersoage/JustAnotherPlayer · **Paquete:** `com.bersoage.justanotherplayer`
- **Basado en:** Just (Video) Player de Marcel Dopita (moneytoo), dominio público (Unlicense). Motor Media3 / ExoPlayer.
- **Pensado para:** Android TV (se prueba en un TV TCL con audio Bluetooth); también anda en teléfono.

## Qué agrega (según su README)
- **Panel de sonido** (quinto botón): potenciador hasta +12 dB, balance izquierda/derecha (también por Bluetooth),
  refuerzo de voces (canal central 5.1/7.1), estéreo siempre y diagnóstico.
- **Efectos:** graves, agudos y eco.
- **Sincronía de audio flotante** (±3000 ms) y **de subtítulos** (±10 s); subtítulos ANSI con acentos.
- **Recuerda cada video** (pistas, modo, velocidad, sincronías, sonido).
- **Traducción automática de subtítulos** (beta 15, `SubtitleTranslator`): ML Kit en el aparato. Sin subtítulos en el idioma
  destino, elige una pista y la traduce; opciones en Ajustes › Subtítulo (traducir, idioma destino, mostrar original).
  El paquete de idioma se baja solo al abrir. No traduce PGS/VobSub ni pistas sin idioma (todavía).
- **Barra** (beta 16): Abrir, Subtítulos (menú propio `SubtitleMenu` con pistas y traducción), Pista de audio, Velocidad,
- **Vertical en teléfono** (beta 17): solo Subtítulos y Pista de audio + ⋮ con el resto. **Ajustes** (beta 17) pausa y conserva el reproductor, no lo rearma.
- **Idioma detectado** (beta 18): pistas de texto sin idioma → ML Kit Language ID con las primeras líneas; «Inglés (SRT) (detectado)», se traducen igual. README con sección «Mejor con FlareBelt».
- **Altura y tamaño de subtítulos** (beta 19): en el menú de subtítulos, con texto de ejemplo y pausa mientras está abierto.
- **☕ Invitame un cafecito** (beta 21): en Ajustes, links a Cafecito y PayPal; en TV o sin navegador, QR (`Qr.java`, `CafeQrPreference`).
  - **Texto nuevo de apoyo** («Ayuda a que … siga creciendo», PayPal primero, con logos): hecho en la app (JustAnotherPlayer beta 22, 2026-12-10). Falta el README.
- **13 idiomas** (beta 23): en, es neutro, pt-BR, zh-CN, ja, ko, de, fr, it, ru, tr, id, hi. Selector en Ajustes › General › Idioma (`Utils.APP_LANGUAGES`, `withAppLanguage`), «¿Error de traducción?» en Acerca de.
- **Ajustes siempre disponible e ícono de idioma** (beta 24, 2026-12-10): el botón de Ajustes del reproductor anda aunque no haya video; ícono 文/A en Ajustes › Idioma.
- **Salvavidas** (beta 20): si queda trabado 15 s (típico en red al adelantar), avisa y rearma el reproductor en la misma posición.
  Aspecto, Sonido, PiP, Ajustes (un click).
- Búfer de red configurable, **Dolby Vision o HDR10** a elección, diseño propio en rojo.
- Avisa de betas nuevas y las baja desde GitHub (con confirmación).

## Compilar y publicar
- Gradle (Groovy), `minSdk 24`, `targetSdk 36`, `compileSdk 37`, sabores `latest` / `legacy` y de distribución.
- Bibliotecas nativas comprimidas en el APK; el traductor (`libtranslate_jni.so`) solo para ARM.
- Compilar en una sesión en la nube: Maven Central limita a Gradle (429); usar un `--init-script` con el espejo
  `https://maven-central.storage-download.googleapis.com/maven2/` (no va al repo).
- Workflow `beta.yml`: cada push publica en la Release **`beta`** el APK con **nombre fijo** `JustAnotherPlayer.apk` (desde la beta 14) y el número en el título de la release.
- **Link fijo** (para recomendarlo desde otras apps): `https://github.com/bersoage/justanotherplayer/releases/download/beta/JustAnotherPlayer.apk`
- `UpdateChecker` lee el número del título; por compatibilidad también entiende `JustAnotherPlayer-betaN.apk`, que se sigue subiendo durante la transición.

> Esta ficha la escribió la charla de G2B leyendo el repo. **La charla de JustAnotherPlayer tiene que completarla y corregirla.**
