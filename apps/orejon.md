# Orejón

- **Repo:** https://github.com/bersoage/Orejon (privado) · **Paquete propuesto:** `app.orejon`
- **Qué es:** audífono de emergencia. Ber es sordo y a veces se olvida los audífonos: Orejón pasa en vivo el micrófono
  del teléfono (o el de un auricular Bluetooth, como micrófono a distancia) a los auriculares, con reducción de ruido,
  ecualizador, amplificación con tope y subtítulos en vivo.
- **Docs:** en el repo, `CLAUDE.md` y `docs/` (REQUISITOS, ARQUITECTURA, PENDIENTES). Leelos enteros antes de tocar nada.
- **Quién la programa:** «su Claude del laburo» (sesión en la nube). La charla que dejó las ideas no programa.
- **Descarga:** https://github.com/bersoage/Orejon/releases/latest/download/Orejon.apk
- **Compilar y publicar:** igual que FlareBelt: push a `main` → Actions compila, firma y publica `beta-N`. Firma en 4 secretos del repo (`KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`=`orejon`, `KEY_PASSWORD`); el `.jks` lo tiene Ber en su Drive, nunca en el repo.
- **Compilar en la nube:** sin SDK de Android en el contenedor; bajarlo de dl.google.com (entorno «Android recauchutado» lo permite): cmdline-tools + `platforms;android-35` + `build-tools;35.0.0`, `local.properties` con `sdk.dir`. Emulador sin KVM anda con `ANDROID_I_WANT_MY_TCG=yes -accel off` (lento, ~5 min en bootear).

## Estado
- **2026-12-11:** repo creado con las ideas.
- **2026-12-11 · beta 1:** escuchar en vivo (mic del teléfono → auriculares), volumen con tope, rampa, limitador, servicio en primer plano, avisos visuales, actualizador y Acerca de. Inglés y español.
  Código: `audio/Engine.kt` (hilo de audio), `audio/Dsp.kt` (limitador, rampa; con tests), `audio/Routes.kt`, `ListenService.kt`, `Live.kt` (estado compartido), `ui/`.
- **2026-12-11 · beta 2:** menos atraso (cola propia corta, se tira lo atrasado, `VOICE_RECOGNITION`), placas USB-C reconocidas, atraso en ms en pantalla. Ber usa un FiiO BTR13.
- **2026-12-11 · beta 3:** elegir micrófono (teléfono, USB-C, cable, Bluetooth en modo llamada; `audio/Bt.kt`).
- **2026-12-11 · beta 4:** Bluetooth sin filtros de llamada; medidor de calidad del micrófono (`BandMeter`). Ber: el micrófono del BTR13 casi no atrasa pero suena horrible (modo llamada).
- **2026-12-11 · beta 5:** reductor de ruido con interruptor (apagado = micrófono crudo, oye lejos), silencio limpio, cortar retumbe, atajos de EQ, balance I/D (`audio/Dsp.kt`, `ui/SoundUi.kt`). El actualizador avisa que el repo es privado en vez de 404.
- Decisiones de `docs/PENDIENTES.md`: 1, 2 y 9 provisorias con la recomendada; el resto sin contestar.

## Puntos delicados (resumen; detalle en ARQUITECTURA)
- Micrófono Bluetooth clásico = calidad de llamada (8/16 kHz). LE Audio, mejor si el auricular lo tiene.
- Salida por Bluetooth tiene 150 a 250 ms de atraso: complica leer los labios. Con cable o USB-C, casi nada.
- Al abrir el micrófono Bluetooth, Android tiende a mandar también la salida al auricular: probar en el Xiaomi.
- Subtítulos: el reconocedor del sistema no comparte el micrófono; en Android 13+ se le pasa nuestro audio (`EXTRA_AUDIO_SOURCE`).
- Servicio de micrófono en Android 14+ solo arranca con la app visible (ojo con el mosaico del panel rápido).
- Limitador siempre prendido. Ber es sordo: ningún aviso solo sonoro.
