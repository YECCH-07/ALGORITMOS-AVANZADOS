# Prompt: Diseñar / mejorar diapositivas en LaTeX Beamer

Copia, pega y completa los `[campos]`:

---

Ayúdame con la diapositiva **#[NUMERO]** ("[TÍTULO_DIAPO]") del archivo `diapositivas/[archivo].tex`.

**Contexto general de la exposición:**
- Tema: comparación de algoritmos SSSP en redes viales reales
- Audiencia: profesor y compañeros del curso Algoritmos Avanzados
- Tiempo total: ~25 diapositivas × ~30 segundos cada una ≈ 12-15 minutos
- Dos expositores: nos turnamos

**Quiero que esta diapositiva:**
- [ ] Tenga un título claro y específico
- [ ] Contenga máximo **3 ideas principales** (regla 3×3: 3 bullets de 3 líneas máximo)
- [ ] Use **una figura/diagrama/tabla** central que valga más que el texto
- [ ] Use el comando `\pause` para revelar progresivamente si tiene 3+ puntos
- [ ] Mantenga el tema visual de Beamer **`metropolis`** ya configurado

**Tipo de contenido específico:**
[ELIGE UNO Y BORRA LOS DEMÁS]
- ALGORITMO: Necesito el pseudocódigo en una caja `algorithm2e` con su complejidad.
- GRAFICO: Necesito un `tikzpicture` con grafo de ejemplo (5-7 nodos) mostrando la ejecución del algoritmo.
- TABLA: Necesito una tabla comparativa (algoritmo × métrica) con `booktabs`.
- FORMULA: Necesito una derivación matemática paso a paso.
- RESULTADO: Necesito incluir gráfica (ya en `graficos/[archivo].png`) con análisis.

**Estilo:**
- Frases cortas, NO oraciones largas.
- Una idea por línea.
- Emojis: NO.
- Iconos `\faIcon{...}` de fontawesome: SÍ, con moderación.

**Salida esperada:**
El bloque `\begin{frame}...\end{frame}` listo para pegar, con notas para el expositor en `\note{...}` (los apuntes que diremos hablando, no los que se ven en pantalla).
