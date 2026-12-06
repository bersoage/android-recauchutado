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
- Búfer de red configurable, **Dolby Vision o HDR10** a elección, diseño propio en rojo.
- Avisa de betas nuevas y las baja desde GitHub (con confirmación).

## Compilar y publicar
- Gradle (Groovy), `minSdk 24`, `targetSdk 36`, sabores `latest` / `legacy` y de distribución.
- Workflow `beta.yml`: cada push publica en la Release **`beta`** el APK con **nombre fijo** `JustAnotherPlayer.apk` (desde la beta 14) y el número en el título de la release.
- **Link fijo** (para recomendarlo desde otras apps): `https://github.com/bersoage/justanotherplayer/releases/download/beta/JustAnotherPlayer.apk`
- `UpdateChecker` lee el número del título; por compatibilidad también entiende `JustAnotherPlayer-betaN.apk`, que se sigue subiendo durante la transición.

> Esta ficha la escribió la charla de G2B leyendo el repo. **La charla de JustAnotherPlayer tiene que completarla y corregirla.**
