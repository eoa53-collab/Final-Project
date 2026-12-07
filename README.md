# STA 556 Final Project — Breast Cancer Diagnostic Measurements

**Author:** Elliot Owusu Addo

**Research question:** How much does the mean cell-nucleus radius differ between malignant and benign breast mass samples, and what uncertainty is associated with that difference?

## Data and provenance

- [Kaggle: Breast Cancer Wisconsin (Diagnostic)](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data)
- Original: Wolberg, W., Street, N., & Mangasarian, O. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B
- Included source: unchanged `breast_cancer.csv` from scikit-learn, renamed `data/raw/wdbc_sklearn.csv`. This is a documented UCI copy, not a Kaggle API download. The first line contains metadata, target 0 represents malignant samples, and target 1 represents benign samples. Original identifiers are not included.
- SHA-256: `fed3eb72d0575ef6192293f5093c6e801b1476b577d0386bf4455504522172ed`.
- Source documentation: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html
- The cleaning notebook uses `data/raw/data.csv` if present; otherwise, it uses the included scikit-learn dataset. The actual data source, file checksum, validation checks and cleaning results are recorded in `data/processed/cleaning_audit.json`. Raw data are never overwritten.

## 1. Set up the environment

Install the required Python dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

Install the Quarto CLI separately using https://quarto.org/docs/get-started/ (the Python `quarto` package is not required). Verify the installation:

```bash
quarto --version
quarto check jupyter
```

PDF rendering requires a LaTeX distribution. If LaTeX is not already installed, install TinyTeX using:

```bash
quarto install tinytex
```

## 2. Optional: use Kaggle directly

With the Kaggle CLI installed and authenticated, run the following commands from the repository root:

```bash
python -m pip install kaggle
kaggle datasets download -d uciml/breast-cancer-wisconsin-data -p data/raw --unzip
```

Alternatively, download `data.csv` manually and place it in `data/raw/`. The cleaning notebook automatically prioritizes this file over the included scikit-learn dataset.

Never commit Kaggle credentials to the repository. Check the dataset's licensing requirements before redistributing raw data.

## 3. Run data cleaning (Jupyter)

Open `notebooks/cleaning.ipynb`, restart the kernel and run all cells, or execute the notebook from the repository root:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/cleaning.ipynb
```

This notebook performs data cleaning, preprocessing and validation and generates the following files:

- `data/processed/analysis_data.csv`: cleaned dataset used for statistical analysis.
- `data/processed/cleaning_audit.json`: documentation of the data source, file checksum, cleaning operations and validation results.

The cleaning notebook does not perform the final statistical analysis or bootstrap procedure. Reusable data-cleaning functions are maintained in `src/cleaning.py`.

## 4. Run statistical analysis (Jupyter)

After successfully completing the cleaning notebook, open `notebooks/analysis.ipynb`, restart the kernel and run all cells, or execute:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/analysis.ipynb
```

The analysis notebook reads the cleaned dataset and performs the descriptive and inferential statistical analyses required to address the research question. It generates summary statistics, visualizations, the observed difference in group means and the corresponding bootstrap confidence interval.

The bootstrap procedure uses 10,000 within-group resampling replicates and a random seed of 556 to ensure reproducibility.

The analysis notebook contains statistical code, tables and figures only. Generated figures are saved in `figures/`, while numerical analysis outputs are saved in `data/processed/`. Reusable statistical and resampling functions are maintained in `src/analysis.py`.

## 5. Render the final report (Quarto)

After running both notebooks, render the final report from the repository root.

For HTML output:

```bash
quarto render reports/project.qmd --to html
```

For PDF output:

```bash
quarto render reports/project.qmd --to pdf
```

The Quarto document `reports/project.qmd` contains the research narrative, methodological descriptions, statistical interpretations, discussion and conclusions. It reads the previously generated analysis outputs and figures rather than repeating the statistical computations or bootstrap procedure.

The rendered reports are saved as:

- `reports/project.html`
- `reports/project.pdf`

This separation ensures that data cleaning, statistical computation and report generation remain independent, transparent and reproducible.

## 6. Run the complete project automatically

The repository includes `run_project.py` to automate the execution workflow.

To execute both Jupyter notebooks in the correct order without rendering the Quarto report:

```bash
python run_project.py --notebook
```

To execute both notebooks and invoke Quarto if it is installed:

```bash
python run_project.py
```

The automated workflow ensures that data cleaning is completed before statistical analysis and that the analysis outputs are available before report rendering.

## Main results

Based on the included dataset snapshot, the observed difference in mean cell-nucleus radius between malignant and benign breast mass samples is:

| Statistic | Result |
|---|---:|
| Observed mean difference (malignant − benign) | 5.316 |
| 95% bootstrap confidence interval | (4.856, 5.789) |
| Bootstrap replicates | 10,000 |
| Random seed | 556 |
| Confidence interval method | Percentile bootstrap |

Malignant breast mass samples have a mean cell-nucleus radius approximately 5.316 recorded units greater than benign samples. The 95% bootstrap confidence interval excludes zero, providing statistical evidence of a difference in the population means under the sampling assumptions.

The analysis establishes a statistical association between breast mass diagnosis and mean cell-nucleus radius. It does not establish causality and should not be interpreted as a standalone clinical diagnostic rule.

## Project structure

```text
.
├── _quarto.yml
├── README.md
├── requirements.txt
├── run_project.py
├── notebooks/
│   ├── cleaning.ipynb
│   └── analysis.ipynb
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   └── analysis.py
├── data/
│   ├── raw/
│   │   ├── wdbc_sklearn.csv
│   │   └── data.csv (optional)
│   └── processed/
│       ├── analysis_data.csv
│       ├── cleaning_audit.json
│       └── bootstrap_results.csv
├── reports/
│   ├── project.qmd
│   ├── project.html (generated by Quarto)
│   └── project.pdf (generated by Quarto)
└── figures/
```

## Reproducibility

The project follows a sequential and reproducible workflow:

```text
Raw data
    ↓
Data cleaning and validation
    ↓
Processed dataset and cleaning audit
    ↓
Statistical analysis and bootstrap resampling
    ↓
Saved numerical results and figures
    ↓
Quarto report rendering
```

All statistical computations are performed in the Jupyter notebooks, while Quarto is used exclusively for presenting the research methodology, results, interpretations and conclusions.

Whenever the raw dataset or statistical analysis code changes, rerun both notebooks in the specified order before rendering the final report. The documented dependencies, data provenance records and fixed random seed support computational reproducibility.
