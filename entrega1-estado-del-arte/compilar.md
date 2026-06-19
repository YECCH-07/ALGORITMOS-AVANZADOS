# Cómo Compilar la Entrega 1

## Requisitos previos
- TeX Live (Linux/Mac) o MiKTeX (Windows) instalado.
- Editor recomendado: VS Code con extensión **LaTeX Workshop**.

## Compilación desde la terminal

```bash
cd entrega1-estado-del-arte

# Opción A: latexmk (más fácil, automático)
latexmk -pdf main.tex

# Opción B: paso a paso
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Compilación desde VS Code

1. Abre `main.tex` en VS Code.
2. Asegúrate de tener la extensión **LaTeX Workshop** activa.
3. Presiona `Ctrl+Alt+B` (Build) o haz clic en el icono ▶ de LaTeX Workshop.
4. El PDF se abre en una pestaña lateral.

## Salida esperada
- `main.pdf` — documento final de la Entrega N°1.

## Antes de subir a Classroom

1. Reemplazar todos los placeholders:
   - `[GRUPO_X]` → tu número de grupo
   - `[APELLIDO_1]`, `[NOMBRE_1]` → datos del integrante 1
   - `[APELLIDO_2]`, `[NOMBRE_2]` → datos del integrante 2
   - `[correo_1]`, `[correo_2]` → códigos de email institucional

2. Renombrar el PDF al formato exacto del profe:
   ```
   GRUPO X_APELLIDO1-APELLIDO2_ALGORITMOS AVANZADOS PARA CAMINOS MAS CORTOS_DOCUMENTO.PDF
   ```

3. Imprimir una copia física para llevar a la exposición.

## Problemas comunes

| Error | Solución |
|-------|----------|
| `! LaTeX Error: File \`IEEEtran.cls' not found.` | Instalar paquete: `tlmgr install ieeetran` |
| `! Undefined control sequence \cite` | Compilar bibtex: `bibtex main` y luego dos veces más `pdflatex` |
| Caracteres extraños en español | Verificar `\usepackage[utf8]{inputenc}` y guardar archivo en UTF-8 |
