# Reglas del usuario (valen para todas las apps y todas las charlas)

1. **Nunca hacer nada hasta que el usuario confirme la orden.** Primero se propone, después se hace.
   "Dale", "hacelo", "ok" o "listo" confirman; "no hagas nada todavía" es esperar.
2. **Los grupos de Q'App aparecen siempre en orden alfabético, en todos lados** (en Q'App y en G2B), sin distinguir mayúsculas
   ni acentos (`Collator.getInstance(Locale("es"))`, `strength = PRIMARY`).
3. **Estilo de las respuestas:** frases cortas, castellano rioplatense, con humor.
4. **Firma** en "Acerca de" de cada app: nombre de la app, versión, **"Creada por Bernardo Soage"**,
   **"Corrientes, Argentina · 2026"**, con el **ícono de la app grande a la derecha** y el texto a la izquierda.
5. **Las apps son separadas**, pero G2B y Q'App se **recomiendan entre sí** y resaltan que juntas son mejores.
6. **Nada de publicidad, ofertas ni cartelitos molestos** en ninguna app. Las donaciones (si se agregan) son opcionales y discretas.
7. **Mismo esquema de publicación en las tres apps:** cada push a `main` compila en GitHub Actions y publica una beta en
   Releases; la app avisa o se actualiza sola. La clave de firma de las betas está en el repo de cada app.
8. Para **Play Store** (más adelante): la versión de Play no puede tener el actualizador propio. Se ve cuando llegue el momento.
9. **Videos de promoción:** animaciones en HTML (se graban a MP4 solo si se pide). Datos siempre ficticios.
   No mencionar temas de Play Store, permisos o accesibilidad en los videos.
