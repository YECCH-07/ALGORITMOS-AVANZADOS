# Siguientes Pasos — Guía Rápida

Este archivo es tu **checklist** para terminar el proyecto. Está organizado por urgencia.

---

## ⚡ AHORA MISMO (5 minutos)

### 1. Reemplazar los placeholders

Abre VS Code y usa `Ctrl+Shift+F` (buscar en todo el proyecto). Reemplaza:

| Placeholder | Reemplazar por |
|-------------|----------------|
| `[GRUPO_X]` | El número de tu grupo (ej. `GRUPO 5`) |
| `[APELLIDO_1]` | Tu apellido completo en MAYÚSCULAS |
| `[NOMBRE_1]` | Tu nombre completo |
| `[APELLIDO_2]` | Apellido de tu compañero/a en MAYÚSCULAS |
| `[NOMBRE_2]` | Nombre de tu compañero/a |
| `[correo_1]` | Tu código institucional (sin @unsaac.edu.pe) |
| `[correo_2]` | Código institucional de tu compañero/a |

Archivos afectados:
- `README.md`
- `entrega1-estado-del-arte/main.tex`
- `entrega2-prototipo/main.tex`
- `entrega3-informe-final/main.tex`
- `diapositivas/entrega1_slides.tex`

### 2. (Opcional) Eliminar carpeta obsoleta

Borra manualmente la carpeta `codigo/grafos/` — fue renombrada a `codigo/datos/`.

---

## 📅 ESTA SEMANA — Entrega N°1 (Estado del Arte)

### 3. Compilar el documento LaTeX

```bash
cd entrega1-estado-del-arte
latexmk -pdf main.tex
```

O en VS Code: abre `main.tex` y presiona `Ctrl+Alt+B` (con LaTeX Workshop instalado).

Salida: `main.pdf` listo para entregar.

### 4. Compilar las diapositivas

```bash
cd diapositivas
latexmk -pdf entrega1_slides.tex
```

### 5. Renombrar PDFs según el formato del profe

```
GRUPO 5_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DOCUMENTO.PDF
GRUPO 5_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DIAPOSITIVAS.PDF
```

### 6. Imprimir el documento físico

Recuerda llevar copia impresa a la exposición.

### 7. Subir al Classroom 24h antes

Solo un integrante sube los archivos.

---

## 📅 PARA EL 18 DE JUNIO — Entrega N°2 (Prototipo)

### 8. Instalar dependencias de Python

```bash
cd codigo
python -m venv venv
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

pip install -r requirements.txt
```

### 9. Completar los algoritmos pendientes

Abre cada archivo con Claude en VS Code y usa el prompt `prompts/02_generar_codigo.md`:

- [ ] `codigo/algoritmos/bellman_ford.py` (esqueleto + comentarios)
- [ ] `codigo/algoritmos/a_star.py` (esqueleto + Haversine ya implementado)
- [ ] `codigo/algoritmos/bidirectional_dijkstra.py` (esqueleto)
- [ ] `codigo/algoritmos/bidirectional_a_star.py` (esqueleto)

Ya están **funcionales**:
- ✅ `codigo/algoritmos/dijkstra.py`
- ✅ `codigo/algoritmos/bfs.py`

### 10. Ejecutar benchmarks

```bash
cd codigo
python -m benchmarks.compare_all
```

Esto genera `resultados_benchmark.csv` con la comparación de los 6 algoritmos.

### 11. Llenar `entrega2-prototipo/main.tex`

Usa el prompt `prompts/01_expandir_seccion.md` para cada sección marcada con `TODO:`.

### 12. Crear diapositivas de la Entrega 2

Copia `diapositivas/entrega1_slides.tex` a `entrega2_slides.tex` y adapta.

---

## 📅 PARA EL 3 DE AGOSTO — Entrega N°3 (Informe Final)

### 13. Experimentos completos

- Correr sobre redes viales reales (Cusco, Lima, Manhattan)
- Múltiples ejecuciones (mínimo 30 por configuración)
- Análisis estadístico (t-test, ANOVA)
- Generar todas las gráficas en `graficos/`

### 14. Refinar el documento IEEE

Llenar `entrega3-informe-final/main.tex` (todas las secciones marcadas con `TODO:`).

### 15. Diapositivas finales

`diapositivas/entrega3_slides.tex` con resultados experimentales completos.

---

## 🧰 USO DE CLAUDE EN VS CODE

Cuando estés trabajando, abre Claude (extensión o panel) y usa los **prompts pre-armados**:

| Prompt | Para qué sirve |
|--------|---------------|
| `prompts/01_expandir_seccion.md` | Llenar una sección del LaTeX |
| `prompts/02_generar_codigo.md` | Implementar un algoritmo en Python |
| `prompts/03_disenar_slides.md` | Crear/mejorar diapositivas |
| `prompts/04_revisar_matematicas.md` | Verificar fórmulas y demostraciones |
| `prompts/05_buscar_papers.md` | Encontrar más papers para el estado del arte |

Solo abre el archivo del prompt, copia su contenido, completa los `[campos]` con tus datos, y pégalo en Claude.

---

## ❓ ¿Algo no funciona?

| Problema | Solución |
|----------|----------|
| `IEEEtran.cls not found` | `tlmgr install ieeetran` (o instalar el paquete completo de TeX) |
| `osmnx` instala lento | Usa `pip install osmnx --no-deps` y luego instala dependencias |
| `metropolis` no compila | Instala con `tlmgr install beamertheme-metropolis` |
| Caracteres raros en el PDF | Verificar que el archivo `.tex` esté en codificación UTF-8 |

---

## 📦 Inventario del proyecto

Tienes **30 archivos** organizados así:

```
ALGORITMOS AVANZADOS/
├── README.md                              ← Plan maestro del proyecto
├── CLAUDE.md                              ← Contexto para Claude en VS Code
├── SIGUIENTES_PASOS.md                    ← Este archivo
├── .gitignore
│
├── entrega1-estado-del-arte/              ← LISTA al 80% — falta reemplazar placeholders
│   ├── main.tex                           ← 18 referencias, 7 secciones, todo en español
│   ├── references.bib                     ← Bibliografía completa
│   └── compilar.md                        ← Cómo compilar
│
├── entrega2-prototipo/
│   └── main.tex                           ← Esqueleto con TODOs
│
├── entrega3-informe-final/
│   └── main.tex                           ← Esqueleto IEEE con TODOs
│
├── diapositivas/
│   └── entrega1_slides.tex                ← 25 diapositivas en Beamer metropolis
│
├── codigo/
│   ├── README.md
│   ├── requirements.txt
│   ├── algoritmos/
│   │   ├── __init__.py
│   │   ├── bfs.py                         ← ✅ FUNCIONAL
│   │   ├── dijkstra.py                    ← ✅ FUNCIONAL con test
│   │   ├── bellman_ford.py                ← 🔧 Esqueleto
│   │   ├── a_star.py                      ← 🔧 Esqueleto (Haversine ya hecho)
│   │   ├── bidirectional_dijkstra.py      ← 🔧 Esqueleto
│   │   └── bidirectional_a_star.py        ← 🔧 Esqueleto
│   ├── datos/
│   │   ├── __init__.py
│   │   ├── sinteticos.py                  ← ✅ FUNCIONAL (3 generadores)
│   │   └── osm_loader.py                  ← ✅ FUNCIONAL
│   └── benchmarks/
│       ├── __init__.py
│       ├── runner.py                      ← ✅ FUNCIONAL
│       └── compare_all.py                 ← ✅ FUNCIONAL
│
├── prompts/                               ← 5 prompts listos para usar con Claude
│   ├── 01_expandir_seccion.md
│   ├── 02_generar_codigo.md
│   ├── 03_disenar_slides.md
│   ├── 04_revisar_matematicas.md
│   └── 05_buscar_papers.md
│
├── graficos/                              ← Aquí guardar figuras del documento
└── referencias/                           ← (Opcional) guardar PDFs de los papers
```

¡Suerte con la entrega!
