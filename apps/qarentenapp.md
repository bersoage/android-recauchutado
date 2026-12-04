# QarentenApp (Q'App)

- **Repo:** https://github.com/bersoage/QarentenApp · **Paquete:** `app.qarentenapp`
- **Reemplaza a:** App Quarantine Pro (descontinuada).
- **Funciona con:** root o Shizuku.

## Qué hace (según su README)
- Congela y descongela apps (`pm disable-user` / `pm enable`), por **grupos** con nombre, ícono (más de 100) y color.
  El ícono del grupo lleva **carámbanos** cuando está congelado.
- **Ventana flotante del grupo** con "Congelar todas" y "Descongelar todas".
- **Tres widgets:** app, grupo y ventana de grupo.
- **Protección por grupo** con huella, bloqueo del celular o contraseña propia.
- Filtros combinables, búsqueda, notificación de apps activas, volver a congelar al reiniciar, temas y acentos.

## Arquitectura (resumen)
- `data/Store.kt`: guarda la configuración en `filesDir/config.json` (formato `qarentenapp-backup`).
- `core/Freezer.kt`: modos root / Shizuku. `core/Bitmaps.kt`: íconos de grupo con carámbanos.
- `ui/PopupActivity.kt`: ventana flotante (exportada; la usa G2B). `ui/ActionActivity.kt`: lanzar y alternar desde accesos directos.
- Look «vidrio ciruela» ([guía](qarentenapp-interfaz.md)): piezas en `ui/Glass.kt` (cian congelar, ámbar activas, degradé violeta-fucsia). La ventana flotante no oscurece el fondo.

## Compilar y publicar
- Kotlin + Compose, AGP 8.5.2, Kotlin 2.0.20, `targetSdk 35`. Cada push a `main` publica `beta-N` en Releases.

> Esta ficha la escribió la charla de G2B leyendo el repo. **La charla de Q'App tiene que completarla y corregirla.**
