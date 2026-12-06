# Cheaper Medicine Finder
### Composition-Based Medicine Matching and Price Comparison

## Project Overview

Cheaper Medicine Finder is a data analytics project that explores how medicine composition information can be used to identify potential matching products and compare their prices.

The project uses a dataset of 253,973 medicine records from India. It applies data cleaning, ingredient extraction, strength normalization, pack-size parsing and composition-based matching to organize medicine records for price comparison.

The processed data is presented through interactive Power BI dashboards and a Streamlit application, allowing users to explore medicine information, compare prices and examine potential savings.

**Project Type:** Data Analytics / Python / Business Intelligence

**Project Status:** Core development completed; portfolio documentation in progress.

---

## Problem Statement

Medicine datasets often contain inconsistent product names, ingredient descriptions, strength formats, packaging information and pricing details.

Comparing medicine prices using product names alone can produce misleading results because different brands may contain similar names but different compositions or strengths.

The project addresses this problem by developing a composition-based data processing and matching workflow.

The objective is to organize medicine records using normalized ingredient identities, strengths, dosage forms and relevant formulation information before performing price comparisons.

---

## Project Objectives

- Audit and understand a large medicine dataset.
- Clean inconsistent medicine and manufacturer information.
- Extract active ingredients and strengths from composition fields.
- Normalize ingredient names and compatible strength units.
- Identify dosage forms and formulation characteristics.
- Parse medicine pack sizes and calculate price per unit.
- Develop composition-based medicine matching groups.
- Compare prices within eligible matching groups.
- Estimate potential savings using normalized prices.
- Build interactive Power BI dashboards for analytical exploration.
- Develop a Streamlit application for medicine searching and price comparison.

---

## Dataset Overview

The project uses an Indian A–Z medicines dataset containing 253,973 records and nine original columns.

| Original Column | Description |
|---|---|
| id | Medicine record identifier |
| name | Medicine name |
| price(₹) | Listed medicine price |
| Is_discontinued | Discontinuation status |
| manufacturer_name | Manufacturer |
| type | Product category |
| pack_size_label | Packaging description |
| short_composition1 | First composition field |
| short_composition2 | Second composition field |

### Initial Dataset Observations

- Total records: 253,973
- Original columns: 9
- Missing values in `composition2`: approximately 55.83%
- Exact duplicate rows: 0
- Records sharing medicine name and manufacturer: 2,928
- Discontinued records: 7,905
- Zero-price records: 4

The initial audit identified inconsistent composition descriptions, missing ingredient information and variations in packaging formats.

These findings guided the subsequent data-cleaning and normalization process.

---

## Technologies and Tools Used

| Technology | Application |
|---|---|
| Python | Data processing and application development |
| Pandas | Data cleaning, transformation and analysis |
| NumPy | Numerical operations |
| RapidFuzz | Fuzzy medicine-name searching |
| PyArrow | Parquet file handling |
| Jupyter Notebook | Exploratory analysis and development |
| Matplotlib / Plotly | Data visualization |
| Power BI | Interactive analytical dashboards |
| Streamlit | Medicine search and comparison application |
| Git and GitHub | Version control and project management |

---

## Project Workflow

The project follows a phased data analytics workflow.

### Phase 0 – Project Setup

- Configured Python, Git and VS Code.
- Created the project environment and directory structure.
- Selected and loaded the medicine dataset.

### Phase 1 – Data Audit

- Examined the dataset structure and dimensions.
- Analysed missing values and duplicate records.
- Inspected price distributions and invalid prices.
- Examined discontinued medicines.
- Investigated ingredient descriptions and pack-size formats.
- Documented initial data quality findings.

### Phase 2 – Data Cleaning and Composition Parsing

- Standardized column names and cleaned text fields.
- Preserved original price information.
- Classified valid, zero and invalid prices.
- Extracted ingredients and strengths from composition fields.
- Normalized ingredient names.
- Applied Paracetamol/Acetaminophen synonym mapping.
- Converted compatible mass units into milligrams.
- Identified product forms and formulation modifiers.
- Generated canonical ingredient signatures and SHA-256 identity keys.
- Established eligibility rules for automatic matching.

**Key result:** 98.51% of ingredient strength records were successfully parsed.

### Phase 3 – Pack-Size Parsing and Price Normalization

- Extracted pack quantities and measurement units.
- Identified pack containers.
- Normalized compatible volume and weight units.
- Calculated price per unit.
- Flagged uncertain packaging descriptions for review.

The normalized price-per-unit calculation follows:

\[
\text{Price per Unit} =
\frac{\text{Medicine Price}}{\text{Pack Quantity}}
\]

Price comparisons are performed only when the relevant units are compatible.

### Phase 4 – Medicine Matching and Price Comparison

- Created normalized ingredient identity keys.
- Developed matching groups using ingredient identity, strength, dosage form and formulation information.
- Created price comparison groups using matching identities and compatible pack units.
- Established price eligibility rules.
- Calculated group minimum, median and maximum price per unit.
- Calculated potential savings per pack and savings percentages.
- Implemented alternative medicine retrieval using medicine identifiers.

Potential savings are estimated using the difference between a product's price per unit and the minimum price per unit in its eligible comparison group.

\[
\text{Potential Savings per Unit}
=
\text{Product Price per Unit}
-
\text{Group Minimum Price per Unit}
\]

\[
\text{Potential Savings Percentage}
=
\frac{\text{Potential Savings per Unit}}
{\text{Product Price per Unit}}
\times 100
\]

### Phase 5 – Validation

- Reviewed 100 matched medicine pairs.
- Reviewed 50 unmatched medicine records.
- Classified reviewed matches as correct, incorrect or uncertain.
- Identified potential missed matches.
- Calculated initial matching precision.

**Initial validation results:**

| Metric | Result |
|---|---:|
| Reviewed matched pairs | 100 |
| Correct matches | 89 |
| Incorrect matches | 5 |
| Uncertain matches | 6 |
| Reviewed unmatched records | 50 |
| Confirmed no-match cases | 38 |
| Uncertain unmatched cases | 10 |
| Potential missed matches | 2 |
| Initial precision | 94.68% |

Precision was calculated as:

\[
\text{Precision} =
\frac{89}{89+5}\times100
=94.68\%
\]

The uncertain cases were excluded from the precision calculation. This is an initial manually reviewed sample, not a guarantee of overall matching accuracy.

### Phase 6 – Exploratory Data Analysis and Power BI

Performed exploratory analysis of the processed medicine dataset and generated eight CSV exports for Power BI.

Developed seven interactive report pages:

1. Medicine Finder – User Dashboard
2. Savings Analysis
3. Price Comparison Analysis
4. Medicine Details
5. Admin Overview
6. Data Quality Analysis
7. Manufacturer Analysis

Implemented:
- KPI cards and summary statistics.
- Interactive medicine selection.
- DAX measures for selected medicine information.
- Visual-level filtering for matching alternatives.
- Price and savings analysis.
- Dosage form, formulation and manufacturer analysis.
- Data quality reporting.

### Phase 7 – Streamlit Application

Developed a Python-based interactive application using Streamlit.

Implemented:
- Exact, partial and fuzzy medicine-name searching.
- Medicine selection using name, manufacturer and medicine ID.
- Selected-medicine details.
- Composition and packaging information.
- Price-per-unit display.
- Potential savings information.
- Comparison records retrieved using `price_group_key`.
- Comparison tables and price visualizations.
- Informational medicine-substitution disclaimer.

The application reuses the processed Phase 4 dataset rather than repeating the data-cleaning and matching pipeline.

---

## Project Architecture

The overall workflow is:

```text
Raw Medicine Dataset
        |
        v
Data Audit
        |
        v
Data Cleaning and Composition Parsing
        |
        v
Ingredient and Strength Normalization
        |
        v
Pack-Size Parsing and Price Normalization
        |
        v
Composition-Based Medicine Matching
        |
        v
Price Comparison and Savings Calculation
        |
        v
Processed Phase 4 Dataset
        |
        +-----------------------+
        |                       |
        v                       v
     Power BI               Streamlit
  Analytical Reports     Interactive Search
        |                       |
        v                       v
  Data Exploration       Price Comparison
```

---

## Project Structure

```text
cheaper_medicine_finder/
│
├── data/
│   ├── raw/
│   │   └── Raw_A_Z_medicines_dataset_of_India.csv
│   │
│   └── processed/
│       ├── medicines_cleaned.parquet
│       ├── medicines_phase3.parquet
│       ├── medicines_phase4.parquet
│       ├── pack_price_extremes.csv
│       └── powerbi/
│
├── notebooks/
│   └── analysis.ipynb
│   └── audit.ipynb
│   └── cleaning.ipynb
│   └── matching.ipynb
│   └── packk_size.ipynb
│   └── validation.ipynb
│
├── src/
│   └── cleaning.py
│   └── matching.py
│   └── pricing.py
│
├── powerbi/
│   └── Cheaper_Medicine_Finder.pbix
│
├── docs/
│   ├── data_quality.md
│   └── NOTES.md
│   └── validation.md
│
├── Results
│   ├── streamlit_medicine_finder.png
│   └── powerbi_user_dashboard.pdf
│   └── powerbi_admin_dashboard.pdf
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How to Run the Application

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd cheaper_medicine_finder
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
python -m streamlit run app.py
```

Open the local address displayed in the terminal, normally:

```text
http://localhost:8501
```

The processed Phase 4 Parquet dataset must be available at the expected project path for the application to load successfully.

---

## Key Project Findings

- The original dataset contains 253,973 medicine records.
- Ingredient strength parsing achieved 98.51% coverage.
- The initial manually reviewed matching sample achieved 94.68% precision, excluding uncertain cases.
- Pack-size parsing achieved 99.99% coverage.
- The project calculates normalized price-per-unit values to support more meaningful price comparisons.
- Composition-based matching provides a structured approach to identifying potential medicine comparison candidates.
- Power BI provides analytical views of medicine prices, savings, manufacturers and data quality.
- Streamlit provides an interactive interface for medicine search and price comparison.

---

## Limitations and Considerations

- Missing or incomplete composition information can prevent reliable matching.
- Unrecognized strength formats and formulation modifiers may affect matching accuracy.
- The initial validation sample does not establish the accuracy of every matching group.
- Some comparison groups require further manual verification.
- Different dosage forms, release characteristics and incompatible pack units must not be treated as directly comparable.
- Listed prices may not represent current retail prices or actual purchase prices.
- Estimated savings are based on the available dataset and are not guaranteed.
- Matching records do not establish clinical equivalence or suitability for substitution.

**Medical safety notice:** This application is an informational price-comparison tool, not a medical recommendation system. Products identified through composition-based matching must not automatically be considered interchangeable. A qualified doctor or pharmacist must confirm the suitability of any substitution.

---

## Future Improvements

- Improve ingredient and strength extraction for complex composition descriptions.
- Refine formulation and release-modifier recognition.
- Expand manual validation of matching groups.
- Improve handling of uncertain and incomplete medicine records.
- Incorporate regularly updated and more comprehensive pricing data.
- Enhance comparison transparency by displaying the matching attributes used for each result.

---

## Project Documentation

For a detailed implementation history, technical decisions and phase-wise findings, refer to:

- `docs/NOTES.md` – Development notes and implementation history.
- `docs/data_quality.md` – Initial dataset audit and data quality findings.

---

## Author

**Personal Data Analytics Portfolio Project**

Developed to demonstrate practical skills in Python, data cleaning, exploratory data analysis, data normalization, composition-based matching, price analysis, Power BI and Streamlit.

