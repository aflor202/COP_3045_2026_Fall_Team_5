# Baseball Salaries and Performance Analysis Pipeline

**COP 3045 — Python II (Fall 2026, Team 5)**

An object-oriented Python data analysis and automated PDF reporting pipeline for Lahman-style MLB batting, fielding, and salary datasets (`yearID >= 2000`). The pipeline consolidates raw CSV files, executes a SQLite persistence roundtrip, cleans and validates records, computes generic and baseball-specific exploratory data analysis (EDA) metrics, renders matplotlib/seaborn figures headlessly, and builds a formatted multi-page ReportLab PDF report.

---

## Architecture & Team Structure

The refactored application follows a **Central Pipeline Facade** pattern with strict one-way dependencies:

```text
OOP_Workflow/main.py  (CLI / argparse / logging / Agg backend)
   │
   ▼
OOP_Workflow/pipeline.py  (PipelineConfig, PipelineResult, AnalysisPipeline)
   │
   ▼
OOP_Workflow/Classes/*  (Domain & stage components)
   ├── DataPreparer + preparation/collection.py
   ├── BaseballDatabase
   ├── DataCleaner
   ├── DataAnalyzer + eda/*
   └── PDFReport
```

| Responsibility Area | Stage / Scope | Implementation Files |
| :--- | :--- | :--- |
| **Data Preparation, Storage & Cleaning** | Load & outer-merge raw CSVs (`yearID >= 2000`), SQLite roundtrip, deduplication, whitespace trimming, numeric coercion | `OOP_Workflow/Classes/data_preparer.py`, `OOP_Workflow/Classes/preparation/collection.py`, `OOP_Workflow/Classes/baseball_database.py`, `OOP_Workflow/Classes/data_cleaner.py` |
| **Exploratory Data Analysis** | Input validation, descriptive statistics, missingness, batting-salary Pearson correlations, league/team/top-player summaries | `OOP_Workflow/Classes/data_analyzer.py`, `OOP_Workflow/Classes/eda/validation.py`, `OOP_Workflow/Classes/eda/non_graphical.py`, `OOP_Workflow/Classes/eda/salary_analysis.py` |
| **Visualizations & PDF Reporting** | Headless PNG generation (generic EDA + 5 baseball salary charts) and ReportLab PDF compilation | `OOP_Workflow/Classes/eda/graphical.py`, `OOP_Workflow/Classes/eda/salary_graphs.py`, `OOP_Workflow/Classes/pdf_report.py` |
| **OOP Orchestration, CLI, Env & QA** | `PipelineConfig` / `AnalysisPipeline` facade, `argparse` CLI, reproducible `environment.yml`, and `pytest` suite | `OOP_Workflow/pipeline.py`, `OOP_Workflow/main.py`, `environment.yml`, `pytest.ini`, `tests/conftest.py`, `tests/test_pipeline.py`, `tests/test_functions.py`

---

## Repository Layout

```text
COP_3045_2026_Fall_Team_5/
├── environment.yml                      # Reproducible Conda environment (COP3045)
├── pytest.ini                           # Pytest discovery & pythonpath configuration
├── README.md
├── OOP_Workflow/
│   ├── __init__.py
│   ├── main.py                          # CLI entry point
│   ├── pipeline.py                      # PipelineConfig, PipelineResult, AnalysisPipeline
│   └── Classes/
│       ├── __init__.py
│       ├── data_preparer.py
│       ├── baseball_database.py
│       ├── data_cleaner.py
│       ├── data_analyzer.py
│       ├── pdf_report.py
│       ├── preparation/                 # Reusable CSV loading & merge helpers
│       └── eda/                         # Validation, non-graphical/graphical EDA, salary modules
├── tests/
│   ├── conftest.py         # Shared testing configuration and fixtures
│   ├── test_functions.py   # EDA unit tests for normal, boundary, and invalid inputs
│   └── test_pipeline.py    # Unit, integration, and CLI tests
└── my_modules/
    ├── 00-Raw_Data/                     # Default input CSVs (Batting.csv, Fielding.csv, Salaries.csv)
    ├── 01-Data_Preparation/             # Legacy preparation scripts & notes
    ├── 02-SQL_Database/                 # Legacy SQLite scripts
    ├── 03-Data cleaning/                # Legacy cleaning script
    └── 04-EDA/                          # Legacy procedural EDA & PDF scripts
```

---

## Environment Setup (Conda)

Create and activate the Conda environment from `environment.yml` (`conda-forge` + `nodefaults`, Python 3.14):

```bash
conda env create -f environment.yml
conda activate COP3045
```

To update an existing `COP3045` environment cleanly:

```bash
conda env update -n COP3045 -f environment.yml --prune
```
## Usage (CLI & Module Entry Point)

Run the application from the repository root:

```bash
python OOP_Workflow/main.py
```

Or run it as a Python module:

```bash
python -m OOP_Workflow.main
```

Alternatively, run the application from inside the OOP_Workflow directory:

```bash
cd OOP_Workflow
python main.py
```

### CLI Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--raw-data-dir` | `my_modules/00-Raw_Data` | Directory containing Batting.csv, Fielding.csv, and Salaries.csv |
| `--output-dir` | `OOP_Workflow/OOP-Outputs` | Output directory for the SQLite database, CSVs, graphs, and PDF report |
| `--report-filename` | `analysis_report.pdf` | Filename for the generated PDF report |
| `--log-level` | `INFO` | Logging verbosity (DEBUG, INFO, WARNING, ERROR) |

Example with custom paths and logging from the repository root:

```bash
python OOP_Workflow/main.py --raw-data-dir my_modules/00-Raw_Data --output-dir OOP_Workflow/OOP-Outputs --report-filename baseball_report.pdf --log-level DEBUG
```

---



### Generated Output Artifacts

All generated artifacts are written into `--output-dir` (default `OOP_Workflow/OOP-Outputs/`):

- `merged_database.db` — SQLite database containing table `consolidated_data_v2`
- `exported_data.csv` — Raw table export from SQLite
- `clean_data.csv` — Deduplicated, trimmed, and type-coerced dataset (37 columns)
- `analysis_results.csv` — Flattened generic EDA statistics table
- `graphs/*.png` — Generic EDA charts (`histogram_*.png`, `missing_values.png`, `correlation_heatmap.png`) plus 5 baseball salary visualizations (`salary_distribution.png`, `salary_batting_correlation.png`, `salary_by_league.png`, `median_salary_by_team_<year>.png`, `highest_paid_players_<year>.png`)
- `analysis_report.pdf` (or custom `--report-filename`) — Formatted multi-page PDF report

---


## Testing and Validation

The application uses pytest to verify individual functions and the complete data analysis pipeline.

Run all automated tests from the repository root:

```bash
python -m pytest -v
```

### EDA Function Unit Tests

The `tests/test_functions.py` file contains 22 test cases covering three functions:

- `numeric_statistics()` calculates descriptive statistics for numerical columns.
- `dataset_overview()` summarizes the dataset structure.
- `missing_value_counts()` identifies missing values across columns.

The tests cover the following categories:

- **Normal cases:** Valid datasets with expected results.
- **Boundary cases:** Single-row datasets, datasets without numerical columns, and columns with all or no missing values.
- **Invalid inputs:** Incorrect data types or invalid values that should raise TypeError or ValueError.

Run these tests independently:

```bash
python -m pytest tests/test_functions.py -v
```

### Pipeline Tests

The `tests/test_pipeline.py` file contains seven tests covering:

- Missing directories and required CSV files.
- Correct execution order of pipeline stages.
- Protection of internal DataFrame data.
- Data cleaning and database operations.
- End-to-end pipeline execution and PDF generation.
- Command-line interface success and failure handling.

Run these tests independently:

```bash
python -m pytest tests/test_pipeline.py -v
```

The complete automated test suite contains 29 test cases.
