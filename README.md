# Proyecto Semestral — Algoritmos Avanzados

**Universidad Nacional de San Antonio Abad del Cusco (UNSAAC)**
**Asignatura:** Algoritmos Avanzados
**Docente:** Mag. Raúl Huillca Huallparimachi
**Integrantes:** PALOMINO AUQUITAYASI Jose Ramiro, CCOSCCO CHAHUA Yeison Emerson
**Grupo:** GRUPO 9

---

## Tema del Proyecto

**Análisis Comparativo de Algoritmos de Búsqueda de Caminos Más Cortos en Redes Viales Reales: Dijkstra, A\*, Bellman-Ford y sus Variantes Bidireccionales**

Este proyecto compara empíricamente seis algoritmos clásicos y modernos para el problema de caminos más cortos con fuente única (Single-Source Shortest Path, SSSP) sobre redes viales reales extraídas de OpenStreetMap, datasets DIMACS, y grafos sintéticos. Adicionalmente, se contextualiza el reciente avance teórico de Duan et al. (STOC 2025) con complejidad O(m log²/³ n) que rompe la barrera de Dijkstra en grafos dispersos.

## Objetivo General

Comparar empíricamente los algoritmos clásicos de caminos más cortos (Dijkstra, Bellman-Ford, A\*, BFS) y sus variantes bidireccionales, evaluando sus ventajas en distintos contextos topológicos (grafos dispersos, densos, redes viales reales).

## Objetivos Específicos

1. Analizar la complejidad computacional y los fundamentos teóricos de cada algoritmo.
2. Implementar los algoritmos en Python utilizando estructuras de datos eficientes (heap binario, cola FIFO).
3. Identificar en qué escenarios prácticos cada algoritmo es superior.
4. Revisar los avances más recientes en la literatura científica, incluyendo el resultado de Duan et al. (STOC 2025).
5. Evaluar críticamente las limitaciones y aplicaciones de cada enfoque.

## Algoritmos a Comparar

| # | Algoritmo | Complejidad | Característica clave |
|---|-----------|-------------|---------------------|
| 1 | BFS | O(n + m) | Baseline para grafos sin pesos |
| 2 | Dijkstra (heap binario) | O((n + m) log n) | Pesos no negativos, óptimo clásico |
| 3 | Bellman-Ford | O(n · m) | Soporta pesos negativos |
| 4 | A\* | O((n + m) log n) | Dijkstra + heurística admisible |
| 5 | Bidirectional Dijkstra | O((n + m) log n)/2 esperado | Búsqueda desde origen y destino |
| 6 | Bidirectional A\* | acelerado en práctica | Combina ambas optimizaciones |

## Datasets

| Dataset | Tipo | Tamaño | Fuente |
|---------|------|--------|--------|
| Cusco, Lima, Manhattan | Red vial real | 5k–500k nodos | OpenStreetMap vía `osmnx` |
| USA road network | Red vial real | 24M nodos | DIMACS 9th Challenge |
| California, Pennsylvania | Red vial real | 1M+ nodos | SNAP Stanford |
| Erdős–Rényi, Barabási–Albert, Grid | Sintéticos | Variable | Generados con NetworkX |

## Cronograma y Entregas

### Entrega N°1 — Estado del Arte
**Fecha:** 04 de mayo de 2026
**Carpeta:** `entrega1-estado-del-arte/`
- Documento con revisión de al menos 16 artículos científicos
- Resumen del algoritmo O(m log²/³ n) de Duan et al. (2025)
- Comparación inicial teórica con Dijkstra
- **Archivo final:** `GRUPO_X_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DOCUMENTO.PDF`

### Entrega N°2 — Análisis Comparativo y Prototipo
**Fecha:** 18 de junio de 2026
**Carpeta:** `entrega2-prototipo/`
- Análisis revisado del estado del arte
- Implementación inicial de los 6 algoritmos
- Comparación de tiempos en grafos generados aleatoriamente

### Entrega N°3 — Informe Final y Resultados
**Fecha:** 3 de agosto de 2026
**Carpeta:** `entrega3-informe-final/`
- Documento final en formato IEEE
- Discusión detallada de resultados experimentales
- Código fuente completo y pruebas reproducibles

## Estructura del Repositorio

```
ALGORITMOS AVANZADOS/
├── README.md                          ← Este archivo
├── CLAUDE.md                          ← Contexto para Claude en VS Code
├── entrega1-estado-del-arte/         ← LaTeX, diapositivas, PDF Entrega 1
│   ├── main.tex
│   ├── secciones/
│   ├── references.bib
│   └── compilar.md
├── entrega2-prototipo/                ← LaTeX, prototipo Entrega 2
│   └── main.tex
├── entrega3-informe-final/            ← LaTeX IEEE final
│   └── main.tex
├── codigo/                            ← Implementaciones en Python
│   ├── algoritmos/
│   ├── benchmarks/
│   ├── datos/
│   └── requirements.txt
├── diapositivas/                      ← Presentaciones LaTeX Beamer
│   └── entrega1_slides.tex
├── graficos/                          ← Figuras generadas
├── referencias/                       ← PDFs de los papers
└── prompts/                           ← Prompts reutilizables para Claude
    ├── 01_expandir_seccion.md
    ├── 02_generar_codigo.md
    ├── 03_disenar_slides.md
    ├── 04_revisar_matematicas.md
    └── 05_buscar_papers.md
```

## Cómo Trabajar en este Proyecto desde VS Code con Claude

1. **Abre el proyecto en VS Code:** `File → Open Folder → ALGORITMOS AVANZADOS`
2. **Asegúrate de tener la extensión de Claude instalada** (Claude Code o Claude for VS Code)
3. **Lee primero `CLAUDE.md`** — contiene el contexto que Claude necesita para ayudarte
4. **Usa los prompts en `prompts/`** copiando y pegando — están listos para usar
5. **Compila el LaTeX:** ver `entrega1-estado-del-arte/compilar.md`

## Comandos Útiles

### Compilar LaTeX (terminal)
```bash
cd entrega1-estado-del-arte
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

### Compilar con latexmk (más fácil)
```bash
latexmk -pdf main.tex
```

### Instalar dependencias Python
```bash
cd codigo
pip install -r requirements.txt
```

## Convención de Nomenclatura para Classroom

Al subir los archivos al Google Classroom, los nombres deben seguir el formato:

```
GRUPO X_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DOCUMENTO.PDF
GRUPO X_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DIAPOSITIVAS.PDF
```

## Observaciones Importantes

- Las diapositivas deben tener en promedio **25 láminas**
- Todos los integrantes exponen
- El trabajo físico impreso debe traerse a la exposición
- Los documentos deben subirse al classroom **24 horas antes de la exposición**
- Solo un integrante del grupo sube el trabajo

## Licencia y Reproducibilidad

Todo el código en `codigo/` está bajo MIT License para fines académicos. Los datasets son de uso público.
