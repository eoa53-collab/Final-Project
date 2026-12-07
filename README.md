# STA 556 Final Project — Breast Cancer Diagnostic Measurements

**Author:** Elliot Owusu Addo  

## 1. Project overview

### Research question

How much does the mean cell-nucleus radius differ between malignant and benign breast mass samples, and what uncertainty is associated with that difference?

The objective of this project is to investigate differences in mean cell-nucleus radius between malignant and benign breast mass samples using descriptive statistics, exploratory data visualization and bootstrap resampling.

### Unit of observation

Each observation represents an individual breast mass sample described by measurements computed from a digitized image of a fine needle aspirate (FNA).

The included dataset contains 569 observations, consisting of 357 benign samples and 212 malignant samples.

### Important variables

| Variable | Description | Type |
|---|---|---|
| `diagnosis` | Classification of a breast mass as malignant or benign | Categorical |
| `radius_mean` | Mean distance from the center of a cell nucleus to points on its perimeter | Numerical |
| `texture_mean` | Mean of the standard deviation of grayscale values | Numerical |

The primary response variable is `radius_mean`, while `diagnosis` defines the two comparison groups. The variable `texture_mean` is included in the exploratory analysis to examine its relationship with cell-nucleus radius.

## 2. Data source and provenance

The data used in this project originate from the Breast Cancer Wisconsin (Diagnostic) dataset.

- **Kaggle:** [Breast Cancer Wisconsin (Diagnostic) Dataset](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data)
- **Original source:** Wolberg, W., Street, N., & Mangasarian, O. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B
- **Scikit-learn documentation:** https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html

### Included dataset

The repository includes an unchanged copy of `breast_cancer.csv` from scikit-learn, renamed:

```text
data/raw/wdbc_sklearn.csv
```

This file is a documented copy of the original UCI dataset rather than a direct Kaggle API download.

The first line contains dataset metadata, and the target variable is encoded as follows:

- `0` represents malignant samples.
- `1` represents benign samples.

The original patient identifiers are not included in the scikit-learn version.

The SHA-256 checksum of the included raw dataset is:

```text
fed3eb72d0575ef6192293f5093c6e801b1476b577d0386bf4455504522172ed
```

To verify the integrity of the included dataset, run the following command from the repository root:

```bash
sha256sum data/raw/wdbc_sklearn.csv
```

The resulting checksum should match the value documented above.

The cleaning notebook prioritizes `data/raw/data.csv` when a Kaggle dataset is available. Otherwise, it uses the included scikit-learn dataset.

The actual data source, file checksum, cleaning operations and validation results are recorded in:

```text
data/processed/cleaning_audit.json
```

Raw data are preserved without modification, and all transformations are performed programmatically.

## 3. Set up the computational environment

All terminal commands in this README should be executed from the repository root.

Clone the repository:

```bash
git clone https://github.com/eoa53-collab/Final-Project.git

cd Final-Project
```

### Install Python dependencies

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

Check the Python version and verify that the installed packages have compatible dependencies:

```bash
python --version

python -m pip check
```

The principal Python packages required for this project are:

- NumPy
- pandas
- Matplotlib
- Seaborn
- Jupyter
- nbconvert
- ipykernel

### Install Quarto

The Quarto command-line interface (CLI) must be installed separately using the official installation instructions:

https://quarto.org/docs/get-started/

The Python `quarto` package is not required and should not be included in `requirements.txt`.

Verify the Quarto installation and its Jupyter configuration:

```bash
quarto --version

quarto check jupyter
```

PDF rendering requires a compatible LaTeX distribution. If LaTeX is not already installed, TinyTeX can be installed using:

```bash
quarto install tinytex
```

TinyTeX is not required when generating only the HTML report.

## 4. Optional: Retrieve the dataset using Kaggle

The included scikit-learn dataset allows the project to be reproduced without requiring a Kaggle account or API credentials.

Alternatively, the dataset can be obtained directly from Kaggle.

Install the Kaggle CLI:

```bash
python -m pip install kaggle
```

After configuring Kaggle authentication, download the dataset:

```bash
kaggle datasets download \
    -d uciml/breast-cancer-wisconsin-data \
    -p data/raw \
    --unzip
```

Alternatively, download `data.csv` manually and place it in:

```text
data/raw/
```

The cleaning notebook automatically prioritizes this file over the included scikit-learn dataset.

The selected source and its checksum are recorded in the cleaning audit. When an alternative dataset is used, the numerical results should be regenerated and verified rather than assumed to match those obtained from the included dataset.

Kaggle credentials, API tokens and passwords must not be committed to the repository. Dataset licensing requirements should also be considered before redistributing raw data.

## 5. Data cleaning and validation

The data-cleaning workflow is implemented in:

```text
notebooks/cleaning.ipynb
```

Open the notebook, restart the kernel and execute all cells, or run the following command from the repository root:

```bash
jupyter nbconvert \
    --to notebook \
    --execute \
    --inplace notebooks/cleaning.ipynb
```

The cleaning workflow includes:

- Inspection of dataset dimensions, column names and data types.
- Standardization of variable names and diagnosis labels.
- Identification of missing values and duplicate observations.
- Validation of important numerical and categorical variables.
- Verification of data integrity.
- Export of the processed dataset and cleaning audit.

The included scikit-learn dataset contains no missing analysis values or duplicate rows requiring removal. All 569 observations are retained after cleaning.

Since the analysis uses a single rectangular dataset, no joins or reshaping operations are necessary to address the research question.

The cleaning notebook generates the following files:

| File | Description |
|---|---|
| `data/processed/analysis_data.csv` | Cleaned dataset used for statistical analysis |
| `data/processed/cleaning_audit.json` | Documentation of the data source, checksum, cleaning operations and validation results |

Reusable data-cleaning and validation functions are maintained in:

```text
src/cleaning.py
```

The cleaning notebook does not perform the final statistical analysis or bootstrap procedure.

## 6. Statistical analysis and visualization

After successfully completing the cleaning notebook, execute:

```text
notebooks/analysis.ipynb
```

The notebook can be executed from the repository root using:

```bash
jupyter nbconvert \
    --to notebook \
    --execute \
    --inplace notebooks/analysis.ipynb
```

The analysis notebook reads the processed dataset and performs the statistical computations required to address the research question.

### Exploratory data analysis

The exploratory analysis includes descriptive statistics and visualizations comparing malignant and benign breast mass samples.

The descriptive summaries include sample sizes, means, standard deviations, medians, minimums and maximums.

The visualizations examine:

- The distribution of mean cell-nucleus radius across diagnosis groups.
- The relationship between mean cell-nucleus radius and texture.
- The bootstrap distribution of the difference in means.
- The estimated difference in means and its associated confidence interval.

### Computational method: Bootstrap resampling

A nonparametric two-sample bootstrap is used to estimate the uncertainty associated with the observed difference in mean cell-nucleus radius between malignant and benign samples.

The statistic of interest is the mean radius of malignant samples minus the mean radius of benign samples.

For each bootstrap replicate:

1. Sample observations with replacement from the malignant group.
2. Sample observations with replacement from the benign group.
3. Preserve the original sample size of each group.
4. Calculate the difference between the two bootstrap sample means.

This procedure is repeated 10,000 times to approximate the sampling distribution of the difference in means.

The bootstrap standard error is calculated from the standard deviation of the bootstrap replicates. A 95% percentile bootstrap confidence interval is constructed using the 2.5th and 97.5th percentiles of the bootstrap distribution.

A random seed of `556` is used to support reproducibility.

Reusable statistical and resampling functions are maintained in:

```text
src/analysis.py
```

Generated figures are saved in `figures/`, while numerical analysis outputs are saved in `data/processed/`.

## 7. Render the final report using Quarto

After successfully executing both notebooks, render the final report from the repository root.

### HTML report

```bash
quarto render reports/project.qmd --to html
```

### PDF report

```bash
quarto render reports/project.qmd --to pdf
```

The Quarto document is located at:

```text
reports/project.qmd
```

It contains the research question, methodological descriptions, statistical results, interpretations, discussion, limitations and conclusions.

The report reads the previously generated numerical results and figures rather than independently repeating the statistical computations or bootstrap procedure.

The expected rendered report files are:

```text
reports/project.html
reports/project.pdf
```

This separation of data cleaning, statistical computation and report generation makes the workflow easier to maintain, verify and reproduce.

## 8. Execute the complete project automatically

The repository includes `run_project.py` to automate the execution workflow.

To execute both Jupyter notebooks in the correct order without rendering the Quarto report:

```bash
python run_project.py --notebook
```

To execute both notebooks and invoke Quarto when it is installed:

```bash
python run_project.py
```

The automated workflow executes data cleaning before statistical analysis and makes the generated outputs available for report rendering.

## 9. Main results

Based on the included scikit-learn dataset, the descriptive results are:

| Diagnosis | Sample size | Mean cell-nucleus radius |
|---|---:|---:|
| Benign | 357 | 12.147 |
| Malignant | 212 | 17.463 |
| Total | 569 | — |

The bootstrap analysis produces the following results:

| Statistic | Result |
|---|---:|
| Observed mean difference (malignant − benign) | 5.316 |
| Bootstrap standard error | 0.240 |
| Lower 95% confidence limit | 4.856 |
| Upper 95% confidence limit | 5.789 |
| Bootstrap replicates | 10,000 |
| Random seed | 556 |
| Confidence interval method | Percentile bootstrap |

### Interpretation

The results indicate that malignant breast mass samples have a mean cell-nucleus radius approximately 5.316 recorded measurement units greater than that of benign samples.

The 95% bootstrap confidence interval ranges from approximately 4.856 to 5.789 units. Since the interval does not include zero, the results provide statistical evidence of a positive difference between the group means under the sampling and independence assumptions.

These findings suggest an association between breast mass diagnosis and mean cell-nucleus radius. However, they do not establish causality or imply that cell-nucleus radius alone is sufficient for clinical diagnosis.


## 10. Project structure

```text
Final-Project/
├── README.md
├── .gitignore
├── _quarto.yml
├── requirements.txt
├── run_project.py
│
├── notebooks/
│   ├── cleaning.ipynb
│   └── analysis.ipynb
│
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   └── analysis.py
│
├── data/
│   ├── raw/
│   │   ├── wdbc_sklearn.csv
│   │   └── data.csv (optional)
│   │
│   └── processed/
│       ├── analysis_data.csv
│       ├── cleaning_audit.json
│       └── bootstrap_results.csv
│
├── reports/
│   ├── project.qmd
│   ├── project.html (generated)
│   └── project.pdf (generated)
│
└── figures/
```

The `notebooks/` directory contains the computational workflow, while `src/` contains reusable Python functions. Raw and processed datasets are stored separately, and generated figures and research reports are maintained in their respective directories.

## 12. Reproducibility

The project follows a sequential computational workflow:

```text
Raw data
    ↓
Data inspection, cleaning and validation
    ↓
Processed dataset and cleaning audit
    ↓
Descriptive statistics and exploratory analysis
    ↓
Bootstrap resampling
    ↓
Saved numerical results and figures
    ↓
Quarto report rendering
```

Reproducibility is supported through:

- Relative file paths.
- Preservation of raw data.
- Documented data sources and provenance.
- Data integrity checks using SHA-256 checksums.
- Explicit data validation.
- Reusable Python functions.
- Documented computational dependencies.
- Fixed random-number seed.
- Separation of data cleaning, statistical analysis and reporting.
- Automated project execution.
- Git and GitHub version control.

Whenever the raw dataset, cleaning procedures or statistical analysis code changes, both notebooks should be rerun in the specified order before rendering the final report.

### Reproducibility verification

To verify the complete workflow from the repository root, execute:

```bash
python -m pip install -r requirements.txt

python -m pip check

python run_project.py --notebook

quarto check jupyter

quarto render reports/project.qmd --to html
```

For the included scikit-learn dataset, verify that:

- The raw dataset checksum matches the documented checksum.
- The cleaning procedure retains 569 observations.
- All required data-validation checks pass.
- The observed difference in means is approximately 5.316.
- The bootstrap confidence interval is approximately (4.856, 5.789).
- The numerical outputs and figures are generated successfully.
- The final HTML report renders without errors.

Exact numerical agreement is expected when the same data snapshot, computational settings and compatible software versions are used.
