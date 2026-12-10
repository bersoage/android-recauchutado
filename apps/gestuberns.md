# GestuBernS (G2B)

**Rediseño vigente:** [especificación integral de la interfaz](gestuberns-interfaz.md) y [recursos visuales](gestuberns-recursos/README.md).

- **Repo:** https://github.com/bersoage/GestuBernS · **Paquete:** `app.gestuberns`
- **Reemplaza a:** GMD Gesture Control (abandonada en 2018; binarios de 32 bits, `targetSdk 25`).
- **Dispositivo del usuario:** Xiaomi 13 Ultra, HyperOS 3, Android 16 (pronto 17), **root con APatch**.
- **Ícono:** mano con dos dedos sobre degradé amarillo-naranja (`#FFD308` → `#FF9F0A`).

## Qué hace
- Lee los toques crudos (`/dev/input/eventN`) con **root o Shizuku** usando el `cat` del sistema (sin binarios propios).
- **Gestos de 1 a 5 dedos:** 8 direcciones, pellizcar, separar, girar, toque, doble y triple toque, mantener.
- **Editor de gestos como GMD (Básico/Avanzado):** estado, funciona en (inicio/apps/notificaciones/bloqueo), acción,
  acciones por app, movimiento, puntos de contacto, áreas y bordes, ejecutar al soltar o inmediatamente, opciones avanzadas.
- **Acciones:** sistema, apps, accesos directos, launchpad, grupo de Q'App, multimedia, interruptores, web, shell, Tasker.
- **Launchpad flotante:** recientes, secciones, carpetas, tamaños, posición, colores, y franja de grupos de Q'App.
- **Modo del servicio:** sin accesibilidad (servicio en primer plano, como GMD), con accesibilidad, o automático.
  Sin root ni Shizuku: tiras invisibles en los bordes para gestos de 1 dedo.
- **Backup** con íconos adentro (JSON), importación de backups de GMD, temas, Material You, actualizador propio.
- **☕ Invitame un cafecito** en Ajustes (beta 19): botones de Cafecito y PayPal, sin avisos.
  - **Texto nuevo de apoyo** («Ayuda a que … siga creciendo», PayPal primero, con logos): hecho en la app (GestuBernS beta 20, 2026-12-10) y en el README.
- **🌍 13 idiomas** (beta 21): inglés por defecto, español neutro, pt-BR, zh-CN, ja, ko, de, fr, it, ru, tr, id e hi. Ajustes › Idioma con ícono 文/A; `Lang.kt` + `t()`/`tp()`; enums con `@StringRes`. «¿Error de traducción?» abre los issues.

## Arquitectura (resumen)
- `engine/`: Kotlin puro y con tests (`app/src/test`): lectura de `input_event`, protocolo multitáctil A/B y reconocedor.
- `service/`: `Brain` (lógica común), `EngineService` (primer plano), `GestuService` (accesibilidad), `ActionRunner`, `TouchReader`.
- `core/`: `Repo` (config.json), `Shell` (root/Shizuku con shell persistente), `Qapp` (lectura de grupos), `Updater`.
- `ui/`: Compose. Pestañas Gestos / Launchpad / Estado / Ajustes. Look «vidrio ahumado» ([guía](gestuberns-interfaz.md), repaso integral en la beta 18): piezas en `ui/Glass.kt`, barra de abajo propia en `ui/Root.kt`, vista previa del gesto en `ui/GesturePreview.kt`, íconos pastel de grupos de Q'app en `ui/QappIcon.kt`.

## Compilar y publicar
- Kotlin + Compose, AGP 8.5.2, Kotlin 2.0.20, `compileSdk/targetSdk 35`, `minSdk 29`.
- Cada push a `main` corre los tests, compila y publica `beta-N` (`.github/workflows/build.yml`).
- Firma: `app/beta.keystore`.

## Notas técnicas que costaron
- Desde Android 11 la shell root de una app **hereda el aislamiento de datos**: para leer `/data/data/<otra app>` hay que ir por
  `/proc/1/root/...` o `nsenter -t 1 -m`.
- Pantalla dividida: HyperOS puede rechazar `GLOBAL_ACTION_TOGGLE_SPLIT_SCREEN`; hay plan B con
  `input keycombination KEYCODE_META_LEFT KEYCODE_CTRL_LEFT KEYCODE_DPAD_LEFT` (sin confirmar que ande en HyperOS).
