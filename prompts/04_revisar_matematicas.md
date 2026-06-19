# Prompt: Revisar matemáticas, complejidades y demostraciones

Copia, pega y completa los `[campos]`:

---

Actúa como un revisor académico riguroso. Revisa la siguiente sección/fórmula/demostración:

```latex
[PEGA AQUÍ EL FRAGMENTO DE LaTeX A REVISAR]
```

**Lo que necesito que verifiques:**

1. **Corrección matemática:**
   - ¿Las fórmulas son correctas?
   - ¿Las definiciones son consistentes con la notación estándar?
   - ¿Hay errores de tipeo en variables (n vs m, V vs E, etc.)?

2. **Análisis de complejidad:**
   - ¿La complejidad afirmada coincide con el pseudocódigo?
   - ¿Está bien explicado de dónde sale el O(...)?
   - ¿Se justifica caso peor vs caso promedio si aplica?

3. **Demostraciones (si aplica):**
   - ¿Cada paso se deduce del anterior?
   - ¿Se citan los teoremas/lemas correctamente?
   - ¿Hay supuestos no declarados (ej. grafo conexo, pesos enteros)?

4. **Consistencia con la literatura:**
   - ¿La notación coincide con CLRS, Sedgewick o el paper de referencia?
   - ¿Cite si la prueba viene de otro paper?

**Formato de la respuesta que quiero:**

```
✅ CORRECTO: [lista de cosas que sí están bien]

⚠️ DUDAS / SUGERENCIAS:
1. [Punto específico] — [explicación] — [propuesta de corrección]
2. ...

❌ ERRORES:
1. [Error] — [por qué es error] — [corrección con LaTeX listo]

📚 REFERENCIAS QUE DEBERÍA CITAR AQUÍ:
- [paper] — [por qué]
```

**Importante:** sé honesto. Si todo está bien, dilo. Si hay un error grave, no lo suavices.
