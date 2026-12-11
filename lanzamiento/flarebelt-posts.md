# FlareBelt: posts de lanzamiento (borradores)

Datos ciertos al 2026-12-11 (beta 132 aprobada por Ber). Cambiá lo que no te cierre antes de pegar.
Links: repo https://github.com/bersoage/FlareBelt · APK https://github.com/bersoage/FlareBelt/releases

## Antes de postear
- Leé las reglas de **cada** subreddit. Muchos piden «Self-promotion» con flair o límite (regla del 10 %).
- Subí **capturas reales** (`design/capturas/fb-01` a `fb-06`) al post. Un post con fotos rinde el triple.
- Mostrá la cara: contestá todos los comentarios las primeras horas.
- No postees en 5 subs el mismo día. Uno por día, y adaptá el texto.

---

## r/AndroidTV (inglés)

**Title:** I got tired of NOVA Video Player's library bugs, so I built FlareBelt: a free, ad-free local video library for Android TV with two-way Simkl sync

**Body:**

Hi all! I'm a solo dev from Argentina. I loved NOVA's library idea but hated its flaws (sources vanishing when the PC was off, duplicates after renaming files, focus jumping to the side menu with the remote). So I built **FlareBelt**.

**What it does**
- Indexes your **mkv/mp4** from internal storage, **USB drives/SD cards** and **Windows shared folders (SMB)**
- Matches with **TMDb**: posters, backdrops, cast, collections, genres. Wrong match? Fix one episode and the whole show is fixed
- **Never deletes what it can't see.** PC off or USB unplugged = "offline", not "gone"
- **File fingerprint:** rename or move a file and it's still recognized, no duplicates
- **Real two-way Simkl sync** (login with a code, no typing passwords on the TV), offline queue, "Continue watching", "Upcoming", your ratings and rankings
- Technical badges: 4K, HDR10, HDR10+, Dolby Vision, Atmos, subtitles
- **Built for the remote:** focus never gets lost. Also works on phones, with 4 widgets
- 13 languages. No ads, no tracking, **GPL-3.0**

It plays with an external player. I recommend **JustAnotherPlayer** (same author): it can auto-translate embedded subtitles offline with ML Kit. You can pick another player too.

**Status:** beta, but I use it every day and updates arrive on their own from GitHub Releases.

Repo + APK: https://github.com/bersoage/FlareBelt
Screenshots are in the post. Feedback, bug reports and "please add X" are all welcome. I read everything.

I test every beta myself on a real Android TV.

---

## r/jellyfin / r/PleX (inglés, más corto, sin vender nada contra ellos)

**Title:** For people with local files and no server: FlareBelt, a standalone library app for Android TV (TMDb + Simkl, GPL-3.0)

**Body:**

Not trying to replace Jellyfin/Plex. This is for when you just have files on a USB drive or a shared folder on your PC and don't want to run a server. FlareBelt indexes them on the TV itself, matches with TMDb, syncs watched status with Simkl, and hands playback to the player you choose. Free, no ads, open source (GPL-3.0). Beta, feedback welcome: https://github.com/bersoage/FlareBelt

---

## r/Android_ES · r/argentina (español)

**Título:** Hice una app gratis y sin publicidad para ordenar tus pelis y series locales en Android TV (con Simkl)

**Cuerpo:**

Buenas! Soy de Corrientes, Argentina. Me harté de las fallas de la biblioteca de NOVA Video Player y armé **FlareBelt**.

- Escanea tus mkv/mp4 de la tele, un **pendrive/disco USB** o la **PC por red (SMB)**
- Las reconoce con **TMDb** (pósters, fondos, reparto, sagas). Si se equivoca, corregís un capítulo y se arregla toda la serie
- **Nunca borra lo que no ve**: PC apagada = «sin conexión», no «borrada»
- Aunque renombres o muevas un archivo, lo reconoce igual (huella de archivo)
- **Sincroniza de verdad con Simkl**, en los dos sentidos
- Pensada para el **control remoto**: el foco no se va solo al menú
- 13 idiomas, sin publicidad, código abierto (**GPL-3.0**)

Se reproduce con el reproductor que elijas. Te recomiendo **JustAnotherPlayer** (del mismo autor), que traduce subtítulos solo y sin conexión.

Está en **beta**, pero la uso todos los días. Link: https://github.com/bersoage/FlareBelt
Críticas, bugs y pedidos, todo bienvenido.

Pruebo cada beta yo en mi tele.

---

## Título corto para Hacker News (opcional)
`Show HN: FlareBelt – local video library for Android TV with Simkl sync (GPL-3.0)`

---

## r/droidappshowcase (inglés) — versión sin links raros
El 2026-12-11 un bot (`domain-guard`) sacó el post de Ber por llevar un link a simkl.com. Solo se deja el link de GitHub, **completo (`https://github.com/bersoage/FlareBelt`) y como link de verdad, no dentro de un bloque de código**: el AutoModerator (Regla 6) saca el post si falta un link aprobado (GitHub, F-Droid, GitLab, XDA, etc.) en el título o en el cuerpo. Un consejo anterior de esta charla decía «sin https» y era un error. Elegir el flair correcto. Nada de links a Simkl, TMDb ni PayPal. Subir el video horizontal en inglés y 3 o 4 capturas, y mirar si el sub pide flair.

**Title:** FlareBelt: a free, ad-free library for your local movies & TV shows on Android TV (Simkl sync, 13 languages)

**Body:**

Hi! I'm a solo dev from Argentina. I liked NOVA Video Player's library idea but got tired of its flaws, so I built FlareBelt.

What it does:
- Indexes your mkv/mp4 files from the TV, USB drives/SD cards and a PC on your network (SMB)
- Matches them with TMDb: posters, backdrops, cast, collections. If it gets one wrong, fix one episode and the whole show is fixed
- Never deletes what it can't see: PC off or USB unplugged = "offline", not "gone"
- Rename or move a file and it's still recognized, no duplicates
- Real two-way Simkl sync, with an offline queue
- HDR10+, Dolby Vision and Atmos badges on every file
- Built for the remote: focus never jumps to the side menu. Also works on phones, with 4 widgets
- 13 languages. Free, no ads, open source (GPL-3.0)

It plays with an external player. I recommend JustAnotherPlayer, same author, which can auto-translate embedded subtitles offline.

Status: beta. I use it every day and test each beta on my own Android TV. Updates arrive by themselves.

Download and source: https://github.com/bersoage/FlareBelt

Feedback and bug reports welcome, I read everything.
