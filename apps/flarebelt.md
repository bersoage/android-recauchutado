# FlareBelt

- **Repo:** https://github.com/bersoage/FlareBelt (público) · **Paquete:** `app.flarebelt`
- **Qué es:** biblioteca de pelis y series para **Android TV** (Android 11, minSdk 30). Los videos los reproduce **JustAnotherPlayer**.
  Un solo APK para TV y teléfono (la interfaz de teléfono completa queda para el final).
- **Docs de diseño:** en el repo, `docs/` (REQUISITOS, UI, ARQUITECTURA, NOVA-REFERENCIA, PENDIENTES) y `design/`.
- **Fuentes de video:** pendrive/USB, almacenamiento de la TV y carpeta de la PC por **SMB**.
  - JAP no abre `smb://` (solo content, file, http/https), así que para SMB hará falta un servidor HTTP local dentro de FlareBelt.
  - JAP devuelve `end_by`, `position` y `duration` (API de MX Player): sirve para el umbral de visto y "Empezadas".
- **Metadatos:** TMDb con la clave del usuario (en `local.properties` o secreto `TMDB_API_KEY`, nunca en el repo). Simkl más adelante
  (el client_secret nunca va en el APK).

## Publicación
- GitHub Actions compila en cada push a `main`. Número de beta = cantidad de releases `beta-*` + 1.
- Publica `FlareBelt-beta-N.apk` y `FlareBelt.apk` (nombre fijo) en la Release `beta-N`, marcada como latest.
- **Firma:** keystore propio (`flarebelt-release.jks`, alias `flarebelt`) **fuera del repo**, en 4 secretos del repo:
  `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. Sin secretos compila pero no publica.
- La app avisa al abrir si hay beta nueva (con la lista de cambios) y tiene "Buscar actualizaciones" en Ajustes.
- Al usuario se le pasa el **link de descarga** en un bloque de código, no el APK.
- Link fijo: `https://github.com/bersoage/FlareBelt/releases/latest/download/FlareBelt.apk`

## Estado
- **Beta 1 (publicada, 2026-12-04):**
  - Esqueleto Compose, ícono adaptativo y banner de TV, fuentes Space Grotesk e Inter.
  - Menú lateral navegable con el control (Inicio, Pelis, Series, Empezadas, Agenda, Buscar, Ajustes) y barra abajo en teléfono.
  - Ajustes con actualizador y Acerca de con la firma y el diafragma grande a la derecha.
  - Firmada con la clave propia y publicada en Releases.
- **Beta 2 (2026-12-04):** el control remoto entra al contenido (tarjetas enfocables, ← o Atrás vuelve al menú) y APK achicado con R8: de 42 MB a 3,3 MB.
- **Orden de trabajo siguiente:** fuentes y escaneo → TMDb → pantallas de TV → reproducción con JAP → Simkl → análisis técnico →
  marcar en bloque y agenda → backup → teléfono.
