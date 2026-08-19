# Tour Booking Sales Analysis

End-to-end data analytics project: raw messy booking records → cleaned dataset → exploratory analysis → Power BI dashboard.

**Tools:** Python (pandas, NumPy), Google Colab, Power BI Desktop

---

## Project structure

```
tour-booking-analysis/
├── data/
│   ├── raw/                          <- original file, never edited
│   └── processed/
│       ├── tour_bookings_clean_v1.csv    (1,723 rows - intermediate)
│       └── tour_bookings_final.csv       (1,711 rows - analysis-ready)
├── scripts/
│   ├── 01_data_cleaning.py
│   └── 02_analysis.py
├── dashboard/
│   ├── dashboard_page1_city_month_package.png
│   └── dashboard_page2_year_season.png
├── FINDINGS.md
└── README.md
```

**Why raw and processed are separate folders:** the raw file is never edited. All cleaning happens in code, and the cleaned output is written elsewhere. If a cleaning decision turns out to be wrong, you rerun the script — the original is always intact. Anyone asking "how did you get from raw to this?" gets the script as the answer. That is reproducibility.

---

## Stage 1 — Environment setup

Google Colab (browser-based, no installation). Jupyter/Anaconda was attempted first but hit a persistent server connection error; Colab removed that obstacle entirely and runs identical Python.

**Trade-off worth knowing:** Colab session storage is deleted when the session ends, so the data file must be re-uploaded each session. Code auto-saves to Google Drive; data does not.

---

## Stage 2 — Raw data

Tour booking records with 16 columns covering booking details, customer info, pricing, and status.

Deliberate problems present in the raw file:

| Problem | Example |
|---|---|
| Inconsistent city spelling | `Goa`, `GOA`, `goa`, `goa `, ` Goa ` — 41 variants for 10 cities |
| Mixed date formats | `2023-09-05`, `07-01-2025`, `17/10/2023`, `05-Jan-24` in one column |
| Numbers stored as text | `Total_Amount` read as `object` |
| Missing values | `Agent_Notes` 50%, `Source_Channel` 9.95%, `Customer_Rating` 5.92% |
| Placeholder values | `Price_Per_Person` of `999999` and `0` |
| Case inconsistency | `POOJA VERMA`, `pooja verma`, `Pooja Verma` |
| US/UK spelling split | `Canceled` and `Cancelled` counted separately |

---

## Stage 3 — Inspection (before touching anything)

Four checks, each answering a different question:

```python
df.info()                    # what type is each column?
df.isnull().sum()            # what is missing, and what percentage?
df.duplicated().sum()        # are there duplicate rows?
df[col].unique()             # what values actually exist?
```

**The `.unique()` check was the most valuable.** It revealed that `City` held 41 distinct values for 10 real cities. Charted uncleaned, Goa's bookings would have split across five bars and it would have looked like a minor destination — with no error message to warn you. This is the category of mistake that produces confident, wrong conclusions.

---

## Stage 4 — Cleaning

Full commented code in `scripts/01_data_cleaning.py`. Summary of decisions:

| Step | Action | Reasoning |
|---|---|---|
| Duplicates | `drop_duplicates()` | Duplicates silently inflate every count and revenue total |
| Whitespace | `.str.strip()` **before** any replacement | `'goa '` and `'Goa'` differ by an invisible character; skipping this makes replacements miss rows silently |
| City | `.str.title()` then map misspellings | Title-case collapses all case variants at once; only genuine typos need manual mapping |
| Booking_Status | `Canceled` → `Cancelled` | Cancelled bookings must be excluded from revenue; impossible while the value is split in two |
| Total_Amount | `pd.to_numeric(errors='coerce')` | Stored as text — no revenue analysis is possible until converted |
| Dates | `format='mixed', dayfirst=True` | Four formats in one column; **day-first is an explicit assumption** based on Indian convention, validated below |
| Agent_Notes, Email, Phone | Dropped | 50% missing / personal data with no analytical role |
| Total_Amount missing | Calculated as `Price × Travellers` | Deriving a true value beats imputing a guess |
| Customer_Rating missing | Median | Mean on a skewed 1–5 scale returns a value nobody gave; median returns a real one |
| Categorical missing | `'Unknown'` | Filling with the mode would invent bookings that never happened |
| Travel_Date missing | Rows dropped (~3%) | A date cannot be invented; no median date is meaningful |
| Price outliers | Kept `1,000–200,000` | The `999999` placeholder distorted mean price by 36% |

### Validation check

```python
bad = clean[clean['Travel_Date'] < clean['Booking_Date']]
# Result: 0
```

Nobody travels before they book. Zero violations is strong evidence the `dayfirst=True` assumption was correct — had it been wrong, dates would have scrambled and this check would have caught it.

### Data retained

| Stage | Rows |
|---|---|
| Raw | 1,840 |
| After cleaning | 1,723 |
| After outlier removal | **1,711** |

**~7% of rows removed**, almost entirely from missing `Travel_Date`. Documented deliberately — "how much data did you lose and why?" is a standard interview question.

---

## Stage 5 — Feature engineering

Raw data records *what happened*. Derived columns let you ask *when*, *how long*, *how far ahead*.

| Column | Built from | Why it was needed |
|---|---|---|
| `Booking_Year`, `Booking_Month` | `Booking_Date` | Cannot group by month without a month column |
| `Travel_Month`, `Travel_Month_Name` | `Travel_Date` | Number sorts correctly; name reads well on a chart axis |
| `Lead_Time_Days` | `Travel_Date − Booking_Date` | How far ahead people book — exists nowhere until calculated |
| `Travel_Season` | `Travel_Month` | 12 bars is noise; 4 shows the pattern |

**Documented caveat:** season buckets are unequal (Summer = 4 months, Post-Monsoon = 3), so Post-Monsoon's low figure is partly a bucket-size artefact rather than pure demand signal.

---

## Stage 6 — Analysis

Full code in `scripts/02_analysis.py`. Findings in `FINDINGS.md`.

The single most important line:

```python
valid = clean[clean['Booking_Status'] != 'Cancelled']
```

A cancelled booking generated no revenue. Including cancellations inflates every total and produces a number no finance team would recognise.

---

## Stage 7 — Power BI dashboard

Screenshots in `dashboard/`.

Visuals built:
1. Sum of Total_Amount by City
2. Average of Total_Amount by City
3. Count of Bookings by Travel Month
4. Sum of Total_Amount by Package_Type
5. Count of Bookings by Booking_Year
6. Sum of Total_Amount by Travel_Season

**Charts 1 and 2 are deliberately paired.** Shimla appears near the top of the total-revenue chart and near the bottom of the average-value chart. That contrast *is* the core finding — the layout makes the point without narration.

### Known issues to fix

- **Month axis is unsorted** (currently Aug, Jul, Dec, May...). Fix: click `Travel_Month_Name` → *Column tools* → *Sort by Column* → `Travel_Month`. Power BI sorts text alphabetically unless told otherwise.
- **Month chart has `Booking_ID` in the legend**, producing a meaningless stacked rainbow. Remove `Booking_ID` from the Legend field and keep it only in Values as a count.
- **`Unknown` category appears in city charts** — filter it out for presentation, or keep it and label it as unrecorded data.

---

## Honest notes

- The dataset is simulated rather than production data. The cleaning problems it contains (mixed date formats, category variants, placeholder values) mirror real-world data issues, and all cleaning and analysis decisions are genuine.
- 2023 and 2025 are partial years, so the apparent 2024 booking peak is a data-coverage artefact, not growth. It should not be presented as a trend.
- Lead time was tested as a hypothesis and found flat across package types — a null result, reported rather than dropped.
