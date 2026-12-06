
# Project Notes – Cheaper Medicine Finder

## Phase 0 – Setup
- Python installed
- Git installed
- VS Code configured
- Dataset selected and loaded

## Phase 1 – Data Audit
- Inspected 253,973 medicine records.
- Standardized column names in the audit copy.
- Checked missing values and duplicate records.
- Analysed price distribution and invalid prices.
- Analysed active and discontinued medicines.
- Inspected medicine composition formats.
- Examined dosage categories and pack-size descriptions.
- Created docs/data_quality.md.

## Important Findings
- composition2 is missing in approximately 55.83% of records.
- No exact duplicate rows were found.
- 2,928 records share a medicine name and manufacturer.
- 7,905 records are discontinued.
- Four records have zero prices.
- The dosage_form column contains only "allopathy".
- The dataset has two separate composition fields.

## Phase 2 – Data Cleaning and Composition Parsing

- Standardized the original dataset column names.
- Cleaned text fields by removing extra spaces and inconsistent whitespace.
- Preserved original price values in `price_original`.
- Classified prices using `price_status`.
- Excluded zero and invalid prices from the cleaned price field without deleting records.
- Parsed medicine ingredients and strengths from composition fields.
- Extracted ingredient names, strength values, units, denominators, and strength bases.
- Identified missing and unrecognized strength formats.
- Normalized ingredient names to lowercase and standardized whitespace.
- Applied synonym mapping for Paracetamol/Acetaminophen.
- Converted compatible mass strengths (mcg, mg, g) into mg.
- Preserved non-mass units such as IU, %, million, billion, and AU.
- Extracted product forms from pack-size descriptions.
- Identified formulation modifiers such as SR, ER, XR, CR, MR, DR, DT, MD, and IR.
- Compared formulation modifiers from medicine names and pack descriptions.
- Flagged uncertain formulation information for manual review.
- Generated canonical ingredient signatures for each medicine.
- Created SHA-256 canonical identity keys.
- Established match-eligibility rules for automatic comparison.
- Validated canonical identity groups for consistency.
- Preserved uncertain and duplicate-component records instead of deleting them.

## Important Findings

- Total medicine records: 253,973.
- Cleaned dataset shape: 253,973 rows × 11 columns.
- Valid prices: 253,969.
- Zero-price records: 4.
- Total ingredient records: 366,144.
- Successfully parsed strengths: 360,677.
- Parser coverage: 98.51%.
- Missing strengths: 5,377 (1.47%).
- Unparsed strengths: 90 (0.02%).
- Unique original ingredient names: 1,718.
- Unique normalized ingredient names: 1,716.
- Paracetamol/Acetaminophen synonym mapping: 275 records.
- Mass strengths converted to mg: 335,336.
- Non-mass strength records preserved unchanged: 25,341.
- Records with unparsed or missing strength normalization: 5,467.
- Product form categories identified: 69.
- Unknown product forms: 143.
- Formulation review required: 5,348 medicine records.
- Duplicate-component medicines flagged for review: 3.
- Match-eligible medicine records: 244,649 (96.33%).
- Medicine records excluded from automatic matching: 9,324.
- Unique eligible canonical identity groups: 14,503.
- Groups containing multiple medicine records: 7,960.
- No inconsistencies found in ingredient signatures, product forms, formulation statuses, or normalized modifiers within eligible identity groups.

## Important Implementation Decisions

- Original raw data and composition values were preserved.
- Zero-price records were retained but excluded from valid price calculations.
- Chemically distinct ingredient salts and forms were not merged.
- Specialized biological potency units were not converted into mass units.
- Unrecognized strength formats were retained for manual review.
- Unspecified formulation was not automatically treated as immediate-release.
- Canonical identity groups represent potential comparison candidates, not confirmed clinical interchangeability.
- Records requiring review were preserved but excluded from automatic matching.



## Phase 3: Pack Size Parsing and Price Normalization

**Status:** Completed

### Dataset
- Input: `data/processed/medicines_cleaned.parquet`
- Output: `data/processed/medicines_phase3.parquet`
- Total records: 253,973
- Output columns: 22

### Pack Size Parsing
- Parsed records: 253,952
- Records requiring manual review: 21
- Parser coverage: 99.99%
- Missing pack-size labels: 0

Parsed: 253,952
Needs review: 21
Missing prices: 4
Valid price-per-unit values: 253,948

### Price Normalization
- Created `pack_quantity`
- Created `pack_unit`
- Created `pack_container`
- Created `pack_parse_status`
- Created `price_per_unit`

Price per unit is calculated by dividing medicine price by the parsed pack quantity, subject to valid price and quantity checks.

### Important Decisions
- Volume units are normalized to millilitres.
- Weight units are normalized to grams.
- Proprietary dosage forms are kept separate.
- Uncertain pack descriptions are retained for manual review.
- Records with missing or invalid prices do not receive a valid price-per-unit value.
- Different measurement units must not be compared directly.

### Limitations
- A successfully parsed pack does not automatically establish clinical or commercial comparability.
- Price comparisons must consider medicine identity, formulation and compatible pack units.
- Unresolved pack descriptions are retained rather than assigned potentially incorrect units.

### Output
`data/processed/medicines_phase3.parquet`

## Phase 4: Medicine Matching and Price Comparison

Status: Completed

### Dataset
- Input: `data/processed/medicines_phase3.parquet`
- Output: `data/processed/medicines_phase4.parquet`
- Total records: 253,973
- Output columns: 37

### Ingredient Identity Matching
- Records with valid ingredient identities: 250,101
- Records with missing or invalid ingredient identities: 3,872
- Unique matching groups: 15,101
- Records with missing matching groups: 143

Matching identities are created using normalized ingredients, ingredient strengths, dosage forms and formulation information.

### Price Grouping
- Unique price groups: 16,111
- Records with missing price groups: 21
- Price-eligible records: 246,043
- Price-ineligible records: 7,930

Price groups are created using matching group identity and compatible pack units.

### Price Comparison
- Created `ingredient_identity_key`
- Created `match_group_key`
- Created `price_group_key`
- Created `price_eligible`
- Calculated group minimum, median and maximum price per unit
- Calculated potential savings against the lowest-priced alternative
- Implemented alternative medicine retrieval using medicine ID

Price per unit is compared only within matching medicine groups with compatible pack units.

### Important Decisions
- Ingredient identities with missing or invalid information are excluded from matching.
- Unknown dosage forms are excluded from matching.
- Unspecified formulation is kept distinct from identified release modifiers.
- Discontinued medicines are excluded from price comparisons.
- Zero-priced records are excluded from price comparisons.
- Pack descriptions requiring manual review are excluded from price comparisons.
- Different pack measurement units are not compared directly.
- Unusually low or high prices should be reviewed rather than automatically removed.
- Matching results represent dataset-based composition and formulation comparisons, not proof of clinical interchangeability.

### Validation
- Verified that invalid ingredient identities do not receive matching or price-group keys.
- Verified that missing matching groups do not receive price-group keys.
- Verified that all price-eligible records have valid identity and grouping keys.
- Verified that discontinued and zero-priced records are excluded.
- Tested alternative retrieval using Augmentin 625 Duo Tablet.
- Successfully saved the Phase 4 dataset.

### Limitations
- Dataset matching does not establish clinical equivalence or suitability for substitution.
- Incomplete ingredient or strength information can prevent reliable matching.
- Unusually low or high prices may require manual verification.
- Price comparisons depend on compatible pack units and correctly parsed quantities.

### Output
`data/processed/medicines_phase4.parquet`


## Phase 5 - Validation

## Validation Results

- Reviewed 100 matched medicine pairs.
- Correct matches: 89.
- Incorrect matches: 5.
- Unsure matches: 6.
- Reviewed 50 unmatched medicine records.
- Confirmed no-match cases: 38.
- Unsure cases: 10.
- Potential missed matches: 2.

## Matching Performance

- Precision: 94.68%.
- Precision calculation: 89 / (89 + 5) * 100.
- Unsure matches were excluded from the precision calculation.
- The validation results provide an initial estimate of matching reliability.

## Important Findings

- The matching system achieved 94.68% precision on the reviewed matched pairs.
- Some incorrect matches remain and represent areas for future improvement.
- Some unmatched records may have potential matches.
- Composition-based matching and price comparison require careful validation.
- A matching result is informational and does not establish medical equivalence.
- Patients should consult a qualified doctor or pharmacist before considering medicine substitutions.

## Phase 5 Completion

- Completed matched-pair validation.
- Completed unmatched-record validation.
- Calculated matching precision.
- Documented validation findings and limitations.
- Accepted the current validation baseline for proceeding to Phase 6.

## Phase 6 Completion

- Completed exploratory data analysis of the processed medicine dataset.
- Analysed price eligibility, missing values, matching groups, dosage forms, formulations, pack units and manufacturer statistics.
- Created eight Python-generated CSV exports for Power BI.
- Imported all eight datasets into Power BI.
- Created the disconnected `MedicineSelector` calculated table.
- Created DAX measures for selected-medicine details, potential savings and matching alternatives.
- Implemented visual-level filtering using `Show Matching Alternatives`.
- Synchronised the medicine selector across user-facing report pages.
- Created seven Power BI report pages covering medicine search, savings analysis, price comparison, medicine details, admin overview, data quality and manufacturer analysis.
- Added interactive visualisations, KPI cards, comparison tables and manufacturer-level analysis.
- Documented analytical limitations, data quality issues and medicine-substitution safety considerations.
- Preserved the original project roadmap by integrating Power BI into Phase 6 without replacing the planned Streamlit application.

## Important Findings

- The processed dataset contains 253,973 medicine records.
- 242,378 records are price-eligible, while 11,595 are price-ineligible.
- Four records have missing prices.
- 25 records have missing price-per-unit values.
- 4,038 records have missing price-group keys.
- The Power BI summary reports 16,020 distinct valid price groups, while an earlier Python analysis reported 15,250 eligible groups. This discrepancy requires reconciliation before reporting a single final count.

## Phase 7 Completion

- Created `app.py` using Streamlit.
- Integrated the Phase 4 processed dataset, `medicines_phase4.parquet`.
- Implemented cached dataset loading using `@st.cache_data`.
- Added exact, partial and fuzzy medicine-name searching using RapidFuzz.
- Implemented medicine selection labels using medicine name, manufacturer and medicine ID.
- Added a selected-medicine details section displaying composition, dosage form, formulation, pack information and price.
- Integrated existing price-per-unit and potential savings calculations.
- Implemented price comparisons using `price_group_key`.
- Filtered comparison records based on price eligibility, discontinuation status and price-per-unit availability.
- Excluded the selected medicine from its comparison results.
- Sorted comparison records by price per unit and listed price.
- Added a comparison table and price visualisation.
- Included an informational disclaimer about medical substitution and estimated savings.
- Preserved the existing Phase 4 processing and matching architecture.

## Important Findings

- Dolo 650 (Medicine ID: 58235) displayed a listed price of ₹34.27 for 15 tablets.
- Its calculated price per tablet was approximately ₹2.28.
- Estimated potential savings were ₹29.31 per pack (85.51%).
- The comparison returned 514 other eligible records in the same price-comparison group.
- Shared matching-group membership does not establish medical equivalence.
- All displayed alternatives require further validation, and a qualified doctor or pharmacist must confirm suitability before substitution.
- Estimated savings are not guaranteed.

