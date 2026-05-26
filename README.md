# Large-Scale Data Processing — Coursework Portfolio

A portfolio of coursework for the **Large-Scale Data Processing** course
(Pontificia Universidad Javeriana), documenting hands-on work with distributed
data processing (Apache Spark / PySpark), ETL and data cleaning, exploratory and
machine-learning analysis, geospatial visualization and web scraping.

**Author:** Daniel Felipe Castro Moreno

> The original notebook and dataset filenames are preserved as submitted. Only
> documentation, licensing and tests were added in this repository pass.

## What is inside

The repository is organised in three areas.

### `Talleres/` — workshops

| Folder | Topic | Key tools |
|--------|-------|-----------|
| `Intro_Python/` | Python fundamentals across 10 notebooks: strings, tuples, lists, sets, dictionaries, conditionals, loops, functions and classes. | Python, Jupyter |
| `Clasificacion/` | Binary classification of the UCI **Bank Marketing** dataset (45,211 rows), comparing five models and handling an 8.5:1 class imbalance. | PySpark MLlib, scikit-learn, Matplotlib, Seaborn |
| `PySpark/` | Introductory Spark lab (`Lab01_Castro.ipynb`) over the stroke dataset. | PySpark |

### `Parcial/` — midterm

`Clean_ML_Water.ipynb` applies **PySpark** and a **Keras/TensorFlow** neural
network to classify river-water quality in India. It builds a Water Quality Index
(WQI) from physicochemical parameters, produces choropleth maps of India's states
with **GeoPandas**, and trains a dense classifier over five quality categories.
See `Parcial/README.md` for the full methodology.

### `Proyecto/` — final project

A Big-Data consulting project for Colombia's Ministry of Education: identifying
territorial, socioeconomic and infrastructure factors behind municipal Saber 11
test results, using Apache Spark across several public datasets (UNIDOS
beneficiaries, fixed-internet access, school enrollment, municipal risk
management, COVID-19, and externally the Saber 11 results). It includes:

- `notebooks/` — exploratory analysis, unsupervised learning and business-question
  notebooks, an OpenWeatherMap API notebook, and a neural-network notebook;
- `scripts/` — Python ETL scripts that turn INS Colombia accessibility-tree JSON
  exports into tidy CSVs, plus Power BI extraction scripts;
- `data/` — the datasets used by the project.

See `Proyecto/README.md` for the full description.

## Big-data topics covered

- Distributed processing and DataFrame APIs with **Apache Spark / PySpark**
- ETL, missing-value handling, outlier treatment and feature engineering
- Supervised classification and unsupervised learning, with class-imbalance
  strategies and metric selection (AUC-ROC, F1, precision/recall)
- Geospatial analysis and choropleth mapping (**GeoPandas**)
- Web scraping and API ingestion (requests, BeautifulSoup, OpenWeatherMap)
- Data-driven business-question analysis

## Repository layout

```
.
├── Parcial/                      # Midterm: water-quality ML with PySpark + Keras
│   ├── Clean_ML_Water.ipynb
│   ├── waterquality.csv
│   ├── Indian_States.*           # Shapefile (and sidecar files)
│   └── README.md
├── Proyecto/                     # Final project: MEN Big-Data consulting
│   ├── data/                     # Source datasets (CSV)
│   ├── notebooks/                # Analysis, ML and API notebooks
│   ├── scripts/                  # ETL + Power BI extraction scripts
│   │   └── tests/                # Standard-library unit tests
│   ├── requirements.txt
│   └── README.md
├── Talleres/                     # Workshops
│   ├── Clasificacion/            # Bank Marketing classification (PySpark MLlib)
│   ├── Intro_Python/             # Python fundamentals notebooks
│   └── PySpark/                  # Intro Spark lab
├── requirements.txt              # Top-level dependencies
├── LICENSE                       # MIT license
└── README.md
```

## Requirements

- **Python 3.x** and **Jupyter** for the notebooks.
- Top-level `requirements.txt`: `matplotlib`, `numpy`, `pandas`, `jupyter`.
- Some notebooks need additional engines/libraries that are **not** in the
  top-level file:
  - Spark notebooks: `pyspark`, `findspark`, plus a local Apache Spark install;
  - `Parcial/Clean_ML_Water.ipynb`: `tensorflow`/`keras`, `geopandas`,
    `seaborn`, `scikit-learn`, `mapclassify`, `adjustText`;
  - `Proyecto/` scripts: `pandas` and, for the Power BI extractors, `requests`.
  - The nested README files specify the exact per-folder dependencies.

Create a virtual environment and install what a given notebook needs, for
example:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## How to run

### Notebooks

Notebooks are documentation of the analysis and are **not executed** as part of
this repository's checks. Open them with Jupyter and install the dependencies
listed by the corresponding nested README:

```bash
jupyter notebook
```

Note that `Parcial/Clean_ML_Water.ipynb` expects Apache Spark under
`/Almacen/Spark`; adjust `findspark.init()` for your environment.

### Standalone scripts (`Proyecto/scripts/`)

These scripts are plain Python and are not notebooks. They read JSON/CSV inputs
and write CSV outputs:

- `procesar_fallecidos_covid.py`, `procesar_positivos_departamento.py`,
  `procesar_tasas_departamento.py` — parse committed INS accessibility-tree JSON
  exports into CSVs. They need `pandas` (used for CSV output). Run from the
  `scripts/` directory, e.g.:
  ```bash
  cd Proyecto/scripts
  python procesar_fallecidos_covid.py
  ```
  This writes to `Proyecto/data/`, so run it only when you intend to regenerate
  the data (it overwrites the tracked CSVs).
- `extraer_casos_municipio_powerbi.py`, `extraer_tasas_municipio_powerbi.py` —
  query Power BI endpoints. They require `requests`, network access and a
  **non-expired** `X-PowerBI-ResourceKey` copied from the browser; they are not
  reproducible offline.

### Tests

The script-level extraction logic has a standard-library test suite (pandas is
stubbed because it is only used for CSV writing):

```bash
python3 -m unittest discover -s Proyecto/scripts/tests
```

## Verification

- **Tests:** `python3 -m unittest discover -s Proyecto/scripts/tests` →
  **8 tests, OK**. They cover the pure JSON-extraction functions
  (`extraer_fallecidos`, `extraer_positivos_departamento`, `extraer_filas`) and
  the `limpiar_tasa` helper, using both synthetic inputs and the committed raw
  exports.
- The top-level `requirements.txt` installs cleanly in a Python 3.14 virtual
  environment (`numpy`, `pandas`, `matplotlib` verified).

### Not locally verified

- **Notebooks were not executed** in this pass: they require Apache Spark,
  TensorFlow/Keras, GeoPandas and other heavy dependencies, and some depend on
  external paths or network services. They are treated as documentation.
- **`extraer_*_powerbi.py`** were not run: they need network access and a live,
  unexpired Power BI session key.
- The `__main__` blocks of `procesar_*.py` were **not run** to avoid overwriting
  the tracked CSV datasets; only their pure extraction functions were exercised.

## Data sources

Public datasets from `datos.gov.co`, Colombia's Ministry of Education (MEN),
the National Unit for Disaster Risk Management (UNGRD), Colombia's National
Health Institute (INS), and UCI/other sources for the workshops. Individual
notebooks and READMEs cite their exact sources.

## License

Released under the MIT License. See [LICENSE](LICENSE).
