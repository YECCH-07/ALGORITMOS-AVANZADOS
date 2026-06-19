# Contexto del Proyecto para Claude

Este archivo contiene el contexto que Claude necesita para ayudarte eficientemente cuando trabajes en este proyecto desde VS Code.

## Resumen del Proyecto

Proyecto semestral del curso **Algoritmos Avanzados** (UNSAAC, docente Mag. Raúl Huillca Huallparimachi). Equipo de 2 integrantes.

**Tema:** Análisis comparativo de algoritmos de caminos más cortos (Dijkstra, A\*, Bellman-Ford, BFS y sus variantes bidireccionales) sobre redes viales reales (OpenStreetMap, DIMACS) y grafos sintéticos.

**Tres entregas:**
1. **04 mayo 2026** — Estado del arte (16+ papers)
2. **18 junio 2026** — Prototipo + comparación experimental
3. **03 agosto 2026** — Informe final IEEE

## Stack Técnico

- **LaTeX:** documentos en formato IEEE (`IEEEtran` class)
- **LaTeX Beamer:** para diapositivas (~25 por exposición)
- **Python 3.10+:** implementaciones de algoritmos
- **Librerías clave:** `networkx`, `osmnx`, `matplotlib`, `numpy`, `pandas`, `heapq`
- **BibTeX:** para referencias bibliográficas

## Convenciones del Proyecto

### Nombres de archivos finales para Classroom
```
GRUPO X_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DOCUMENTO.PDF
GRUPO X_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DIAPOSITIVAS.PDF
```

### Estilo de redacción del documento
- Idioma: **Español formal académico**
- Fórmulas matemáticas usando `$...$` y `\[...\]`
- Pseudocódigo con `algorithm2e` o `algorithmicx`
- Figuras siempre con caption descriptivo y label `\label{fig:...}`
- Tablas con caption y label `\label{tab:...}`
- Referencias citadas como `\cite{key}`

### Estilo de código Python
- Type hints (`from typing import ...`)
- Docstrings estilo Google
- Cada algoritmo en un archivo separado en `codigo/algoritmos/`
- Benchmarks centralizados en `codigo/benchmarks/`
- Reproducibilidad: usar `random.seed(42)`, `np.random.seed(42)`

## Algoritmos Implementados / a Implementar

| Archivo | Algoritmo | Estado |
|---------|-----------|--------|
| `codigo/algoritmos/bfs.py` | BFS | A implementar |
| `codigo/algoritmos/dijkstra.py` | Dijkstra con heap binario | A implementar |
| `codigo/algoritmos/bellman_ford.py` | Bellman-Ford | A implementar |
| `codigo/algoritmos/a_star.py` | A\* con heurística Haversine | A implementar |
| `codigo/algoritmos/bidirectional_dijkstra.py` | Bidirectional Dijkstra | A implementar |
| `codigo/algoritmos/bidirectional_a_star.py` | Bidirectional A\* | A implementar |

## Referencias Clave (estado del arte)

El paper estrella del profesor es:

> **Duan, R., Mao, J., Mao, X., Shu, X., & Yin, L. (2025).** *Breaking the Sorting Barrier for Directed Single-Source Shortest Paths.* STOC 2025. arXiv:2504.17033.

Este paper presenta un algoritmo determinista en O(m log²/³ n) para SSSP en grafos dirigidos con pesos reales no negativos, rompiendo la barrera de Dijkstra para grafos dispersos. **Lo mencionamos en el estado del arte pero NO lo implementamos** (es demasiado complejo).

## Cómo Pedirle Ayuda a Claude en este Proyecto

Mira la carpeta `prompts/` — hay 5 prompts listos para usar:
1. `01_expandir_seccion.md` — para expandir secciones del documento LaTeX
2. `02_generar_codigo.md` — para implementar un algoritmo en Python
3. `03_disenar_slides.md` — para crear/mejorar diapositivas
4. `04_revisar_matematicas.md` — para verificar fórmulas y demostraciones
5. `05_buscar_papers.md` — para encontrar más referencias

## Reglas para Claude al Modificar este Proyecto

1. **NO inventes citas bibliográficas.** Si una referencia no está en `references.bib`, pídela al usuario o búscala antes.
2. **Mantén el estilo IEEE** en todos los documentos formales.
3. **Usa pseudocódigo claro** antes de implementar — primero explica, después codea.
4. **Comenta el código en español** para que coincida con el idioma del documento.
5. **Cuando agregues figuras**, guárdalas en `graficos/` y referencias desde el LaTeX.
6. **No borres los placeholders** `[GRUPO_X]`, `[APELLIDO_1]`, `[APELLIDO_2]` sin que el usuario te dé los valores.
7. **Verifica complejidades** matemáticamente antes de afirmarlas.

## Entorno de Desarrollo Recomendado

- **VS Code** con extensiones:
  - LaTeX Workshop
  - Python (Microsoft)
  - Claude (si está disponible)
- **TeX Live** o **MiKTeX** instalado
- **Python 3.10+** con virtualenv

## Comandos Frecuentes

```bash
# Compilar entrega 1
cd entrega1-estado-del-arte && latexmk -pdf main.tex

# Compilar diapositivas
cd diapositivas && latexmk -pdf entrega1_slides.tex

# Ejecutar benchmark Python
cd codigo && python -m benchmarks.run_all
```
