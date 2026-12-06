# Leer primero (para cualquier charla de Claude)

Este repo es la **memoria compartida** entre todas las charlas que trabajan en las apps de Bernardo.
Ninguna charla sabe lo que hicieron las otras, salvo lo que esté escrito acá.

## Al empezar
1. Leé [REGLAS.md](REGLAS.md). Son obligatorias.
2. Leé la ficha de la app en la que vas a trabajar (`apps/…`) y, si toca G2B o Q'App, [integracion/gestuberns-qapp.md](integracion/gestuberns-qapp.md).
3. Mirá las últimas entradas de [BITACORA.md](BITACORA.md) y [pendientes.md](pendientes.md).
4. Para buscar en el código gastando menos tokens: [herramientas/graphify.md](herramientas/graphify.md) (instalarlo al arrancar, solo `graphify update .`).

## Al terminar algo (OBLIGATORIO)
Cada vez que se publique un cambio (un commit, una beta, un documento, una decisión del usuario):
1. **Agregá una entrada arriba de todo en [BITACORA.md](BITACORA.md)** con este formato:
   ```
   ## AAAA-MM-DD · <app> · <charla>
   - Qué se hizo (y número de beta si hubo).
   - Decisiones del usuario que haya que recordar.
   ```
2. **Actualizá la ficha de la app** si cambió algo de lo que describe (funciones, arquitectura, cómo se compila).
3. **Actualizá [pendientes.md](pendientes.md):** tachá lo hecho y sumá lo nuevo.
4. Si cambiaste algo del **contrato entre apps**, actualizá [integracion/gestuberns-qapp.md](integracion/gestuberns-qapp.md)
   y avisale al usuario que la otra app puede necesitar un ajuste.

Escribir acá **no** necesita confirmación aparte: es parte de terminar el trabajo que el usuario ya aprobó.

## Cómo se escribe
- En castellano rioplatense, claro y corto.
- Sin secretos: nada de claves, contraseñas ni datos personales de terceros.
- Commits con mensaje en castellano que diga qué cambió.
