# GestuBernS · Guía de interfaz de vidrio ahumado

La dirección visual elegida el 4 de diciembre de 2026 combina vidrio grafito con el degradé amarillo a naranja del logo. La maqueta de Gestos y Nuevo gesto es la referencia visual de esta guía.

## Identidad visual

| Elemento | Aplicación |
| --- | --- |
| Logo | Reutilizá el recurso original de la mano marfil con dos dedos y sus trazos de movimiento. |
| Acción principal | Degradé de `#FFD308` a `#FF9F0A`, con texto e ícono grafito. |
| Fondo y paneles | Fondo grafito oscuro, capas de gris humo y bordes finos de baja opacidad. |
| Texto e íconos | Marfil para títulos y texto principal, gris claro para detalles, amarillo para la selección y los controles activos. |
| Estado | Verde acompañado de la etiqueta «Motor activo» cuando corresponda. |

En Compose, centralizá la paleta y reutilizá los estilos de superficies, botones y navegación. Lográ el vidrio con capas y bordes sutiles, de modo que el diseño funcione en Android 10 y siga siendo legible cuando el desenfoque no esté disponible. Conservá las preferencias existentes de tema y color.

## Pantallas

1. **Gestos.** Arriba, una tarjeta compacta con el último gesto detectado y el estado real del motor. Si todavía no se detectó ninguno, mostrá el estado vacío. Cada fila muestra el ícono de la acción, el nombre, la cantidad de dedos, el movimiento y su interruptor. Al tocar la fila se abre el editor. Ubicá **Nuevo gesto** por encima de la navegación y dejá que la lista se desplace.
2. **Nuevo gesto y edición.** Conservá **Básico** y **Avanzado**. Mostrá una vista previa que cambie con el movimiento y la cantidad de dedos elegidos. En el bloque principal, agrupá **Acción**, **Movimiento**, **Dedos** y **Ejecutar**. Mantené disponibles las opciones actuales de áreas, bordes, acciones por app y demás condiciones. Usá **Guardar gesto** como acción principal.
3. **Launchpad.** Llevá el vidrio ahumado al panel flotante. Asegurá contraste sobre fondos claros y oscuros. Respetá la configuración de tamaño, posición, colores y transparencia, junto con las carpetas, recientes y grupos de Q'App.
4. **Estado y Ajustes.** Aplicá la misma jerarquía de texto, superficies e íconos a los controles existentes. Conservá las cuatro pestañas **Gestos**, **Launchpad**, **Estado** y **Ajustes**.

## Implementación y revisión

- Trabajá primero en el tema y las superficies de Compose, después en Gestos y su editor, y finalmente en Launchpad, Estado y Ajustes.
- Reutilizá el estado y los flujos actuales del motor, los permisos, la configuración, los respaldos y la integración con Q'App. Los grupos de Q'App conservan el orden alfabético definido en [REGLAS.md](../REGLAS.md).
- Verificá contraste, áreas táctiles de al menos 48 dp, etiquetas para TalkBack y lectura con tamaño de fuente ampliado. Revisá el editor con teclado abierto y los botones con los márgenes del sistema.
- Probá crear, editar, activar y desactivar gestos existentes. Revisá que el editor represente correctamente de uno a cinco dedos, que el último gesto se actualice y que el Launchpad se pueda leer sobre distintas apps. Compilá y corré los tests existentes antes de integrar el cambio.
