# Orejón

- **Repo:** https://github.com/bersoage/Orejon (privado) · **Paquete propuesto:** `app.orejon`
- **Qué es:** audífono de emergencia. Ber es sordo y a veces se olvida los audífonos: Orejón pasa en vivo el micrófono
  del teléfono (o el de un auricular Bluetooth, como micrófono a distancia) a los auriculares, con reducción de ruido,
  ecualizador, amplificación con tope y subtítulos en vivo.
- **Docs:** en el repo, `CLAUDE.md` y `docs/` (REQUISITOS, ARQUITECTURA, PENDIENTES). Leelos enteros antes de tocar nada.
- **Quién la programa:** Ber pidió que la haga «su Claude del laburo» (otra sesión). Esta charla solo dejó las ideas.

## Estado
- **2026-12-11:** repo creado con las ideas. **Sin código.** Antes de la beta 1, preguntarle a Ber las decisiones de `docs/PENDIENTES.md`.

## Puntos delicados (resumen; detalle en ARQUITECTURA)
- Micrófono Bluetooth clásico = calidad de llamada (8/16 kHz). LE Audio, mejor si el auricular lo tiene.
- Salida por Bluetooth tiene 150 a 250 ms de atraso: complica leer los labios. Con cable o USB-C, casi nada.
- Al abrir el micrófono Bluetooth, Android tiende a mandar también la salida al auricular: probar en el Xiaomi.
- Subtítulos: el reconocedor del sistema no comparte el micrófono; en Android 13+ se le pasa nuestro audio (`EXTRA_AUDIO_SOURCE`).
- Servicio de micrófono en Android 14+ solo arranca con la app visible (ojo con el mosaico del panel rápido).
- Limitador siempre prendido. Ber es sordo: ningún aviso solo sonoro.
