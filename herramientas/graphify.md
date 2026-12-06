# graphify: mapa del código para gastar menos tokens

Probado el 2026-12-06 en la charla de GestuBernS (FlareBelt). Repo: `Graphify-Labs/graphify` (Apache-2.0). Paquete de PyPI: **`graphifyy`** (con dos "y"; es el del repo, revisado).

## Para qué sirve
Arma un grafo del código (clases, funciones, quién llama a quién) y Claude le pregunta al grafo en vez de abrir archivos enteros.
- Armarlo **no gasta tokens**: `graphify update .` lee el código con tree-sitter, sin IA. FlareBelt: 3 segundos, 851 nodos, 1913 conexiones.
- Una pregunta ("dónde se marca un capítulo visto y se manda a Simkl") devolvió ~1.600 tokens. Leer los 3 archivos donde está la respuesta: ~8.000.
- `graphify-out/GRAPH_REPORT.md` (~2.000 tokens) sirve de mapa al arrancar.
- **No usar `/graphify` completo en estos repos:** manda subagentes a leer los docs y eso sí quema tokens. Solo `graphify update .` (código).
- No reemplaza leer los docs: la regla de Ber ("siempre leé los docs") sigue. Sirve para saber qué líneas leer.

## Instalar (cada sesión nueva, el contenedor se borra)
```bash
uv tool install graphifyy
graphify install              # skill en ~/.claude/skills/graphify y renglón en ~/.claude/CLAUDE.md
```
Pendiente: ponerlo en el script de arranque del entorno "Android recauchutado" para que esté siempre (necesita la aprobación de Ber en el cartel del entorno).

## Usar en un repo
```bash
cd /home/user/<repo> && graphify update .     # 3 s, sin tokens
graphify query "pregunta en lenguaje común"   # tope 2000 tokens (opción --budget)
graphify explain "NombreDeFuncion"
graphify path "A" "B"
```
- `graphify-out/` va al `.gitignore` (pesa ~1,8 MB y se rearma en segundos).
- Hook opcional: `graphify claude install --project` avisa antes de Read/Grep que conviene preguntar al grafo. **Modo suave, nunca `--strict`** mientras exista el problema de abajo (estricto bloquea leer archivos que el grafo no ve bien).
- Desactivar el registro de preguntas: `GRAPHIFY_QUERY_LOG_DISABLE=1`.

## Problema conocido: Kotlin con `; private set` en el mismo renglón
El lector de Kotlin (tree-sitter-kotlin) no entiende esto:
```kotlin
var x by mutableStateOf(1); private set
```
y pierde todo el `object`/`class` que lo contiene. En FlareBelt quedaron mal leídos `Player`, `Simkl` (nada), `Library`, `Nav` (Levels.kt), `Tech` y uno más: justo los más grandes. Por ejemplo no encuentra `markMany` ni `changedMany`.
Con `private set` en el renglón de abajo anda perfecto (probado):
```kotlin
var x by mutableStateOf(1)
    private set
```
Hay 24 renglones así entre FlareBelt y GestuBernS (6 archivos). **Arreglo propuesto, sin hacer:** pasarlos a dos renglones (no cambia nada del comportamiento) y reportarlo a Graphify. Esperar el "hacelo" de Ber.
