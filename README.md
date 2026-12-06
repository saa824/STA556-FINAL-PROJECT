# Do Mainstream Customers in the Young Singles and Couples Life Stage Pay More per Pack of Chips?

*A Permutation Test and Bootstrap Analysis of Retail Loyalty-Card Data*

A GitHub repository for Samuel Anoff Addo, STA 556 final project.

## Question


Do customers in the **Mainstream** tier of the **Young Singles and Couples** life stage
pay a higher average price per pack of chips than all other customers, and is the
difference larger than chance?

## Data source

1. **Dataset:** Quantium retail analytics simulation, made up of two files: transaction data, where each row is one product on one transaction, and customer data, where each row is one loyalty card
2. **Source:** Quantium Data Analytics simulation (grocery retail chain)
3. **Format:** CSV, stored at `data/raw/Q_Transaction_Data.csv` and `data/raw/Q_Purchase_Behaviour.csv`
4. **Size:**
   - Transactions: 264,836 rows and 8 columns: DATE, STORE_NBR, LYLTY_CARD_NBR, TXN_ID, PROD_NBR, PROD_NAME, PROD_QTY, TOT_SALES
   - Customers: 72,637 rows and 3 columns: LYLTY_CARD_NBR, LIFESTAGE, PREMIUM_CUSTOMER
5. **Period:** July 2018 to June 2019


## Project structure

```
STA556-FINAL-PROJECT/
├── README.md                              # project description and how to run
├── requirements.txt                       # Python packages needed to run everything
├── _quarto.yml                            # Quarto settings (code runs from the project root)
├── .gitignore                             # files Git should not track
│
├── data/
│   ├── raw/                               # original data, never modified
│   │   ├── Q_Transaction_Data.csv
│   │   └── Q_Purchase_Behaviour.csv
│   └── processed/                         # produced by code from the raw data
│       ├── processed_data.csv             # cleaned and joined data with derived features
│       └── cleaning_log.csv               # records removed at each cleaning step
│
├── src/                                   # reusable functions
│   ├── __init__.py                        # makes src importable from the report
│   ├── describe.py                        # variable tables: type and meaning of each column
│   ├── cleaning.py                        # standardise names, remove non-chip products and outliers
│   ├── features.py                        # pack size, brand, price per pack, card-level summary
│   └── stats.py                           # permutation test, bootstrap, segment intervals
│
├── notebooks/                             # the working analysis
│   ├── 01_Cleaning_Join.ipynb             # data description, cleaning, joining, features
│   ├── 02_Descriptive_Exploration.ipynb   # descriptive summaries and exploratory plots
│   └── 03_Statistical_Analysis.ipynb      # permutation test, bootstrap, validation
│
├── reports/
│   ├── final_project.qmd                  # the write-up: text, tables and figures from code
│   ├── final_project.html                 # rendered report
│   └── final_project.pdf                  # PDF version of the report
│
└── figures/                               # figures saved by the notebooks and the report
```

## How to Run

All commands are run from the repository root.
1. Clone this repository.

2. Requirements : Install

- Python 3 (developed with 3.14)
- [Quarto](https://quarto.org/docs/get-started/) (developed with 1.10.19)
- Git

3. Create and activate a virtual environment, then install the packages:

   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1        # Windows PowerShell
   # source .venv/bin/activate       # macOS / Linux
   pip install -r requirements.txt
   ```
   If PowerShell blocks the activation script, run
`Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` once and try again.

4. Render the report:

   ```
   quarto render reports/final_project.qmd
   ```

This runs all the analysis code and writes `reports/final_project.html`, which
holds the full write-up with its tables and figures. It also saves the figures
to `figures/`. Rendering takes a couple of minutes because of the bootstrap
and permutation steps. The random seed is fixed (556), so every run gives the
same numbers. The report stops with an error if one of its built-in checks fails.


5. Optional: rebuild the processed data and rerun the notebooks

The processed files in `data/processed/` are included, so step 4 works as it is.
To rebuild them from the raw data, run the notebooks in `notebooks/` in order,
each from top to bottom (Restart Kernel and Run All):

1. `01_Cleaning_Join.ipynb` reads `data/raw/`, cleans and joins the data, and writes `data/processed/`.
2. `02_Descriptive_Exploration.ipynb` makes the descriptive summaries and exploratory figures.
3. `03_Statistical_Analysis.ipynb` runs the permutation test, the bootstrap and the validation checks.

The raw data in `data/raw/` is never modified.

6. Optional: render the PDF version

A rendered PDF is already included at `reports/final_project.pdf` and can be viewed directly without installing additional software.

To regenerate the PDF, install TinyTeX if LaTeX is not already installed:

```bash
quarto install tinytex
```

Then run:

```bash
quarto render reports/final_project.qmd --to pdf
```

The HTML and PDF versions contain the same analysis, tables, and figures.


## Method

1. **Outcome:** Price per pack, which is total sales divided by packs bought, calculated once per loyalty card (71,287 cards), so that customers with many purchases are not counted many times

2. **Groups:** The focus group is the Young Singles and Couples life stage in the Mainstream tier (7,917 cards). The comparison group is all other cards, meaning every other combination of life stage and tier (63,370 cards)

3. **Statistic:** The difference in mean price per pack, focus group minus comparison group

4. **Permutation test:** Segment labels are shuffled 10,000 times, keeping group sizes fixed, to show the gaps that chance alone produces. The test is one-sided, because the question asks whether the focus group pays more. The one-sided p-value is the share of shuffled gaps at least as large as the observed one, with 1 added to the numerator and denominator

5. **Bootstrap:** Each group is resampled with replacement 10,000 times, and the middle 95% of the resampled gaps gives a 95% percentile interval for the gap

6. **Checks:** The functions were tested on simulated data with a known gap, repeated under five different seeds, and compared with `scipy.stats.bootstrap` and `scipy.stats.permutation_test`


## Main Findings

Mainstream Young Singles and Couples pay about **$0.284 more per pack** than all other
customers (about 7.4% higher). None of the 10,000 permutations produced a difference
at least as large as the observed one, which gives an estimated one-sided Monte Carlo
p-value of approximately 0.0001, the smallest attainable with 10,000 permutations. The
95% bootstrap interval for the gap is **$0.266 to $0.301**. This is an association
only: pack size and brand are not controlled, so the data do not show why the gap
exists. See the Limitations section of the report.


