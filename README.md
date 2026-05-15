# Mini Proyecto RSAD — Análisis de Redes Sociales

Transformación del dataset tabular *Daily Social Media Active Users* (Kaggle) en una red de similitud conductual analizable con técnicas de SNA: centralidades, detección de comunidades (Louvain, Leiden) y diseño multicapa.

## Estructura

```
Mini-Proyecto RSAD/
├── docs/
│   └── propuesta_investigacion.md   # Documento académico completo (12 secciones)
├── src/                              # Pipeline modular
│   ├── config.py
│   ├── acquisition.py                # Descarga vía kagglehub
│   ├── cleaning.py                   # Limpieza y validación
│   ├── features.py                   # Feature engineering
│   ├── networks.py                   # Simple, bipartita, multicapa
│   ├── metrics.py                    # Centralidades, densidad, clustering
│   ├── communities.py                # Louvain y Leiden
│   ├── visualization.py              # Plots y exportación a Gephi
│   └── main.py                       # Orquestador
├── notebooks/
│   └── analisis_completo.ipynb       # Notebook reproducible
├── data/                             # Datos crudos y procesados (gitignore)
├── outputs/
│   ├── figures/                      # PNG generados
│   ├── graphs/                       # .gexf, .graphml para Gephi
│   └── metrics/                      # CSVs con métricas
├── requirements.txt
├── mini_research_prompt.md           # Prompt original del proyecto
└── README.md
```

## Instalación

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> **Nota Windows:** `python-igraph` y `leidenalg` pueden requerir *wheels* precompiladas. Si fallan, instalar desde https://www.lfd.uci.edu/~gohlke/pythonlibs/ o usar conda:
> `conda install -c conda-forge python-igraph leidenalg`

## Autenticación Kaggle

`kagglehub` requiere credenciales en `~/.kaggle/kaggle.json` o variables de entorno:

```powershell
$env:KAGGLE_USERNAME = "tu_usuario"
$env:KAGGLE_KEY      = "tu_api_key"
```

## Ejecución

### Pipeline completo
```powershell
python -m src.main
```

### Por etapas
```powershell
python -m src.acquisition      # 1. descarga
python -m src.cleaning         # 2. limpieza
python -m src.features         # 3. features
python -m src.networks         # 4. construcción de grafos
python -m src.metrics          # 5. métricas
python -m src.communities      # 6. comunidades
python -m src.visualization    # 7. visualización
```

### Notebook
```powershell
jupyter notebook notebooks/analisis_completo.ipynb
```

## Salidas esperadas

- `outputs/graphs/simple_knn.gexf` — red simple de similitud (k-NN).
- `outputs/graphs/bipartite_user_platform.gexf` — red bipartita.
- `outputs/graphs/multilayer_*.gexf` — capas L1–L4 de la red multicapa.
- `outputs/metrics/centralities.csv` — métricas de centralidad por nodo.
- `outputs/metrics/communities_summary.csv` — particiones de comunidades.
- `outputs/figures/*.png` — visualizaciones diagnósticas.

## Documento académico

La propuesta completa (Research Title, Problem, Question, Objectives, Methodology, etc.) está en `docs/propuesta_investigacion.md`.

## Licencia

Uso académico (curso RSAD).
