# Build Instructions for IEEE Paper

Since `pdflatex` was not found in the local environment, you will need to compile the paper externally (e.g., on a machine with TeX Live installed or on Overleaf).

## Files Required
Ensure you have the entire `paper/` directory, which should contain:
- `main.tex`: The primary source file.
- `references.bib`: The bibliography file.
- `figures/`: Folder containing `cash_comparison.png` and `inventory_comparison.png`.

## Compilation Steps (Local TeX Live/MiKTeX)
Run the following commands in the terminal within the `paper/` directory:

```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Compilation Steps (Overleaf)
1. Create a new project on [Overleaf.com](https://www.overleaf.com/).
2. Upload `main.tex`, `references.bib`, and the `figures/` folder.
3. Click "Recompile".
