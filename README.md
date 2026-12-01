# STA556-FINAL-PROJECT
A GitHub Repo For Samuel Anoff Addo : STA556 FINAL PROJECT

# Do Mainstream Young Singles/Couples Pay More Per Pack of Chips?

## Question

Do customers in the **Mainstream Young Singles/Couples** segment pay a higher
average price per pack of chips than all other customers, and is the difference
larger than chance?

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
├── README.md                          # project description and how to run
├── requirements.txt                   # Python packages needed to run everything
├── _quarto.yml                        # Quarto settings (run from the repository root)
│
├── data/
│   ├── raw/                           # original data, never modified
│   │   ├── Q_Transaction_Data.csv
│   │   ├── Q_Purchase_Behaviour.csv
│   │   
│   └── processed/                     # produced by code from the raw data
│       ├── processed_data.csv         # cleaned and joined data with derived features
│       └── cleaning_log.csv           # records removed at each cleaning step
│
├── src/                               # reusable functions
│   ├── cleaning.py                    # standardise names, remove non-chip products and outliers
│   ├── features.py                    # pack size, brand, price per pack, card-level summary
│   └── stats.py                       # permutation test, bootstrap, segment intervals
│
├── notebooks/                         # the working analysis
│   ├── 01_Analysis.ipynb              # cleaning, joining, features
│   ├── 02_Analysis.ipynb              # descriptive summaries and exploratory plots
│   └── 03_Statistical_Analysis.ipynb  # permutation test, bootstrap, validation
│
├── reports/
│   └── final_project.qmd              # the write-up: text, tables and figures from code
│
└── figures/                           # figures saved by the notebooks and the report
```


## Method

The outcome is price per pack (total sales divided by packs bought), computed
once per loyalty card so that customers with many purchases are not counted many
times. The focus segment is compared with all other cards using:

- a **permutation test** (10,000 shuffles, two-sided) for the question "could chance produce this gap?";
- a **percentile bootstrap** (10,000 resamples) for the size and precision of the gap.

The methods are checked on simulated data with a known gap, under five different
seeds, and against SciPy. The random seed is 556.

## Headline result

Mainstream Young Singles/Couples pay about **$0.28 more per pack** than all other
customers (about 7% higher). No shuffled gap reached the observed one
(permutation p = 0.0001, the smallest value the procedure can report), and the
95% bootstrap interval for the gap is **$0.266 to $0.301**. This is an
association only: pack size and brand are not controlled, so the data do not
show why the gap exists. See the Limitations section of the report.

## How to Run

All commands are run from the repository root.

1. Create and activate a virtual environment, then install the packages:

   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1        # Windows PowerShell
   # source .venv/bin/activate       # macOS / Linux
   pip install -r requirements.txt
   ```

2. Install [Quarto](https://quarto.org/docs/get-started/) (developed with 1.10.19, Python 3.14).

3. Render the report:

   ```
   quarto render reports/final_project.qmd
   ```

   This produces `reports/final_project.html`, which contains all text, tables
   and figures, generated from the code. The figures are also saved to `figures/`.

The processed files in `data/processed/` are included, so the report renders
directly. To rebuild them from the raw data, run `notebooks/01_Analysis.ipynb`
from top to bottom.



The notebooks are the working record of the analysis. The report is
self-contained and is the document to read.
