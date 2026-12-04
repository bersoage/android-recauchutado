# Integración GestuBernS ↔ Q'App

Las dos apps son **separadas**. G2B lee y usa cosas de Q'App; este archivo dice cuáles, para que ninguna charla las rompa sin avisar.

## 1. La idea del combo (lo que las dos apps tienen que vender)

> **Q'App congela** las apps que casi no usás: no gastan batería ni memoria, no escuchan el micrófono, no leen la pantalla,
> nada de publicidad, ofertas ni mensajitos. **GestuBernS te las abre** en el momento justo, con un gesto o desde el
> launchpad, que funciona como un launcher a mano en cualquier pantalla.
> **Tener 100 apps instaladas, pero ninguna molestando de fondo.** Todo limpio, fluido y ágil hasta que lo necesitás.

Ejemplo de uso del usuario: 3 dedos ↑ = grupo **Bancos**; 3 dedos ← = grupo **Sociales**; 2 dedos ↘ = launchpad con todo.

**Lo que ya hace G2B para recomendar a Q'App:**
- Tarjeta **"Mejor con Q'App ❄️"** en la pestaña Estado, que se puede ocultar y entonces pasa a Ajustes. Dice "Abrir Q'App" si está instalada y "Conseguir Q'App" (link a sus Releases) si no.
- Una línea en "Acerca de" y una sección **"❄️ Mejor con Q'App"** en el README.

**Lo que falta en Q'App** (ver también [pendientes.md](../pendientes.md)): lo mismo pero al revés.
- Una tarjeta "Mejor con GestuBernS".
- Una línea en Acerca de y una sección en el README.
- Si G2B está instalada, "Abrir GestuBernS" (`app.gestuberns`); si no, link a https://github.com/bersoage/GestuBernS/releases/latest.
- Está **pendiente de confirmación del usuario**: proponerlo, no hacerlo solo.

---

## 2. Cómo G2B usa a Q'App: **CONTRATO, no romper**

G2B depende de estas cosas de Q'App. Si alguna cambia, hay que avisar para adaptar G2B.

### 2.1 Paquete
- `app.qarentenapp`. G2B lo declara en `<queries>` para poder verlo.

### 2.2 Lectura de los grupos (con root)
- G2B lee **`/data/data/app.qarentenapp/files/config.json`** (el `config.json` de `Store`).
  - Lo lee desde el espacio global del sistema (`/proc/1/root/...` o `nsenter -t 1 -m`), porque desde Android 11 la shell
    root de una app hereda el aislamiento de datos y no ve la carpeta de otra app.
  - Lo hace cada vez que se abre el launchpad, en silencio.
- Sin root, G2B también acepta un **backup de Q'App** (mismo formato JSON).
- **Campos que G2B usa de cada grupo** (`config.groups[]`):
  - `id`: String; tiene que ser estable, porque G2B lo guarda.
  - `name`.
  - `icon`: clave del catálogo `IconCatalog` o `"app:paquete"`.
  - `color`: índice de la paleta.
  - `packages`.
- Si se renombra o cambia de lugar cualquiera de esos campos, o se mueve `config.json`, G2B deja de ver los grupos.

### 2.3 Dibujo de los íconos de grupo
- G2B **copió** de Q'App, para dibujar los grupos idénticos:
  - la fuente `res/font/material_icons.ttf`;
  - las claves y glifos de `IconCatalog`, con el mapa `legacy`;
  - la paleta `Bitmaps.groupBase`;
  - el dibujo de `Bitmaps.group()`: degradé, glifo blanco, nieve y carámbanos.
- Si se agregan íconos nuevos al catálogo, cambia la paleta o cambia el dibujo, G2B queda desactualizada (los íconos nuevos
  salen como carpeta) hasta copiarlos de nuevo. **Avisar** cuando pase.

### 2.4 Abrir un grupo desde G2B
- G2B abre la ventanita del grupo con:
  ```
  Intent(ACTION_VIEW).setClassName("app.qarentenapp", "app.qarentenapp.ui.PopupActivity")
      .putExtra("mode", "group").putExtra("id", <id del grupo>)
      .addFlags(NEW_TASK or CLEAR_TASK)
  ```
- **`PopupActivity` tiene que seguir `exported="true"`** y aceptar los extras `mode=group` / `id`.
- Q'App es la que descongela y abre las apps: G2B solo le pide que abra el grupo.

### 2.5 Otros accesos que el usuario usa (importados de GMD)
- `PopupActivity` con `S.mode=drawer` → el **cajón de cuarentena** ("Cuarentena" en el launchpad).
- `ActionActivity` con `action=app.qarentenapp.LAUNCH` y `S.id=<paquete>` → abre una app congelada (por ejemplo AppDash).
- Ícono de "Cuarentena": recurso `app.qarentenapp:mipmap/ic_launcher` (G2B lo toma del paquete de Q'App).

---

## 3. Estado del launchpad de G2B con Q'App

- Pestaña **Launchpad → "Grupos de Q'App ❄️"**:
  - **Importar / Actualizar** (con root) o **Desde un backup de Q'App**.
  - Muestra los grupos con sus íconos y la fecha.
- Cada launchpad puede tener **abajo de todo una franja de Q'App**:
  - Filas configurables (0 a 6) y color propio (azul hielo por defecto).
  - Encabezado **[ícono G2B] 🔗 [ícono Q'App] Q'App**.
  - Se eligen **qué grupos** van en cada launchpad, siempre en orden alfabético.
- Acción **"Grupo de Q'App…"**: un gesto o un ítem del launchpad abre un grupo puntual.

---

