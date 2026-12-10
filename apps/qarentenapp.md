# QarentenApp (Q'App)

**Rediseño vigente.** [Especificación completa de la interfaz pastel](qarentenapp-interfaz.md).

- **Repo:** https://github.com/bersoage/QarentenApp · **Paquete:** `app.qarentenapp`
- **Reemplaza a:** App Quarantine Pro (descontinuada).
- **Funciona con:** root o Shizuku.

## Qué hace (según su README)
- Congela y descongela apps (`pm disable-user` / `pm enable`), por **grupos** con nombre, ícono (más de 100) y color.
  Ícono de grupo pastel con relieve; congelado lleva un **copito** (desde la beta 25).
- **Ventana flotante del grupo** con "Congelar todas" y "Descongelar todas".
- **Tres widgets:** app, grupo y ventana de grupo.
- **Protección por grupo** con huella, bloqueo del celular o contraseña propia.
- Filtros combinables, búsqueda, notificación de apps activas, volver a congelar al reiniciar, temas y acentos.
- **☕ Invitame un cafecito** en Ajustes (beta 27): botones de Cafecito y PayPal, sin avisos.
  - **Pendiente (Ber, 2026-12-09):** cambiar al texto nuevo de apoyo, igual que FlareBelt beta 117, en la app y en el README. Texto exacto en `pendientes.md`.

## Arquitectura (resumen)
- `data/Store.kt`: guarda la configuración en `filesDir/config.json` (formato `qarentenapp-backup`).
- `core/Freezer.kt`: modos root / Shizuku. `core/Bitmaps.kt`: íconos de grupo pastel. `ui/Pastel.kt`: colores, Nunito y componentes del tema pastel. Encabezado «QuarentenApp» con las secciones en fila (`BrandBar` en `ui/GroupsScreen.kt`, beta 26).
- `ui/PopupActivity.kt`: ventana flotante (exportada; la usa G2B). `ui/ActionActivity.kt`: lanzar y alternar desde accesos directos.

## Compilar y publicar
- Kotlin + Compose, AGP 8.5.2, Kotlin 2.0.20, `targetSdk 35`. Cada push a `main` publica `beta-N` en Releases.

> Esta ficha la escribió la charla de G2B leyendo el repo. **La charla de Q'App tiene que completarla y corregirla.**
