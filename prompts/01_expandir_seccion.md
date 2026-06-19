# Prompt: Expandir una sección del documento LaTeX

Copia, pega y completa los `[campos]`:

---

Eres mi co-autor académico en este proyecto sobre algoritmos de caminos más cortos. Necesito que expandas la sección **"[NOMBRE DE LA SECCIÓN]"** del documento LaTeX ubicado en `[RUTA AL .tex]`.

**Contexto:**
- Documento en formato IEEE en español
- Audiencia: profesor de Algoritmos Avanzados, estudiantes de pregrado en Ing. Informática
- Tema del proyecto: comparación experimental de Dijkstra, A\*, Bellman-Ford, BFS y variantes bidireccionales sobre redes viales reales

**Requisitos:**
1. Mínimo [N] párrafos, máximo [M].
2. Incluye al menos [K] citas usando `\cite{key}` con keys que ya existen en `references.bib`. Si necesitas una cita nueva, márcala con `\cite{POR_AGREGAR_descripcion}` y dime después qué papers agregar.
3. Si introduces fórmulas matemáticas, usa `\begin{equation}...\end{equation}` con label.
4. Si describes un algoritmo, incluye su pseudocódigo con `algorithm2e`.
5. Mantén el estilo formal académico en español.

**Lo que NO quiero:**
- No copies texto literal de Wikipedia ni de fuentes web.
- No inventes referencias bibliográficas.
- No uses bullet points como sustituto de prosa académica — esto va en un IEEE.

**Salida esperada:**
El bloque de LaTeX listo para pegar en `main.tex`, sin preámbulo ni explicaciones (esas las pongo yo como `% comentarios` si las necesito).
