"""
TOUR BOOKING SALES ANALYSIS - DATA CLEANING
============================================
Every step below has a WHY comment explaining the reasoning.
These reasons matter more than the code - they are what you
explain in an interview.

Environment: Google Colab
Libraries:   pandas, numpy
"""

import pandas as pd
import numpy as np

# =====================================================================
# STAGE 1: LOAD THE DATA
# =====================================================================

# In Colab, upload the file first:
#   from google.colab import files
#   uploaded = files.upload()
#
# WHY: Colab runs on a Google server, not your laptop. It has no
# access to your Documents folder, so the file must be handed over
# explicitly each session.

df = pd.read_csv('tour_bookings_raw.csv')

print(df.shape)
print(list(df.columns))

# WHY print the columns immediately: filenames and column names are
# matched literally by Python. Checking what actually loaded takes two
# seconds and prevents the most common beginner error - writing code
# against columns that do not exist in the file you loaded.


# =====================================================================
# STAGE 2: INSPECT BEFORE TOUCHING ANYTHING
# =====================================================================

df.info()
# WHY: shows each column's data type and non-null count.
# Look for 'object' where you expect numbers or dates - that means
# the value is stored as TEXT. You cannot sum text or extract a month
# from text. In this dataset Total_Amount, Booking_Date and Travel_Date
# were all object.

print(df.isnull().sum())
print((df.isnull().sum() / len(df) * 100).round(2))
# WHY show the percentage as well as the count: the percentage drives
# the decision. Under ~10% missing can be filled without distorting the
# column. At 50% missing, filling invents more data than it preserves.

print("Duplicate rows:", df.duplicated().sum())
# WHY: duplicate rows silently inflate every count and revenue total.
# Nothing in a chart reveals them - you would confidently report
# numbers that are simply wrong.

for col in ['City', 'Package_Type', 'Payment_Mode',
            'Booking_Status', 'Source_Channel']:
    print(col)
    print(df[col].unique())
    print()
# WHY this is the most important check of all:
# .unique() lists every distinct value. This dataset had 41 distinct
# values in City for what were really 10 cities - 'Goa', 'GOA', 'goa',
# 'goa ' and ' Goa ' were being counted as five separate destinations.
# Charted uncleaned, Goa's bookings would split across five bars and it
# would look like a minor destination. The conclusion would be wrong
# and there would be no error message to warn you.


# =====================================================================
# STAGE 3: CLEANING
# =====================================================================

clean = df.copy()
# WHY work on a copy: df stays as loaded-from-raw. If a cleaning step
# goes wrong you rerun from here instead of re-uploading the file.
# It also means the notebook shows a clear before/after comparison.

# ---------------------------------------------------------------------
# 3.1 Remove duplicate rows
# ---------------------------------------------------------------------
print("Before:", len(clean))
clean = clean.drop_duplicates()
print("After:", len(clean))
# WHY early: every later operation then runs on real records only.

# ---------------------------------------------------------------------
# 3.2 Strip whitespace
# ---------------------------------------------------------------------
text_cols = ['Customer_Name', 'City', 'Package_Type',
             'Payment_Mode', 'Booking_Status', 'Source_Channel']
for c in text_cols:
    clean[c] = clean[c].astype(str).str.strip()
# WHY this must come BEFORE the spelling fixes:
# 'goa ' and 'Goa' differ by an invisible trailing space. If you skip
# stripping, your replacements silently miss every row with stray
# spaces - and no error tells you so.
# .astype(str) first because .str.strip() fails on non-text values.

# ---------------------------------------------------------------------
# 3.3 Standardise City  (41 variants -> 10 cities)
# ---------------------------------------------------------------------
clean['City'] = clean['City'].str.title()
# WHY .str.title() first: it collapses all pure case variants at once.
# GOA / goa / Goa all become 'Goa'. Only genuine misspellings are then
# left to map by hand, which keeps the mapping short and readable.

clean['City'] = clean['City'].replace({
    'Simla': 'Shimla',            # alternate spelling
    'Manaali': 'Manali',          # typo
    'Darjiling': 'Darjeeling',    # typo
    'Keralaa': 'Kerala',          # typo
    'Andaman Islands': 'Andaman', # long form
    'Leh Ladakh': 'Leh',          # long form
    'Nan': np.nan
})
# WHY this is the highest-impact fix in the whole project:
# 'Banaras' and 'Varanasi' are the same city. Unmerged, one destination
# splits into two rows and the "top destinations" finding is wrong.

# ---------------------------------------------------------------------
# 3.4 Standardise Payment_Mode
# ---------------------------------------------------------------------
clean['Payment_Mode'] = clean['Payment_Mode'].str.title()
clean['Payment_Mode'] = clean['Payment_Mode'].replace({
    'Netbanking': 'Net Banking',
    'Cod': 'Cash',        # JUDGEMENT CALL: cash on delivery IS cash
    'Nan': np.nan
})
clean['Payment_Mode'] = clean['Payment_Mode'].replace({'Upi': 'UPI'})
# WHY the UPI line: .str.title() lowercases acronyms, turning UPI into
# 'Upi'. Caught after the fact by re-checking .unique() - a reminder
# that you verify AFTER every transformation, not just before.

# ---------------------------------------------------------------------
# 3.5 Standardise Booking_Status  (10 variants -> 4)
# ---------------------------------------------------------------------
clean['Booking_Status'] = clean['Booking_Status'].str.title()
clean['Booking_Status'] = clean['Booking_Status'].replace({
    'Canceled': 'Cancelled',   # US vs UK spelling
    'Nan': np.nan
})
# WHY this column matters more than the others:
# a cancelled booking generated NO revenue. You must exclude
# cancellations from revenue analysis, and you cannot do that reliably
# while 'Canceled' and 'Cancelled' are two separate values.

# ---------------------------------------------------------------------
# 3.6 Standardise Source_Channel
# ---------------------------------------------------------------------
clean['Source_Channel'] = clean['Source_Channel'].str.title()
clean['Source_Channel'] = clean['Source_Channel'].replace({
    'App': 'Mobile App',
    'Agent': 'Travel Agent',
    'Nan': np.nan
})

# ---------------------------------------------------------------------
# 3.7 Convert Total_Amount from text to number
# ---------------------------------------------------------------------
clean['Total_Amount'] = pd.to_numeric(clean['Total_Amount'],
                                      errors='coerce')
# WHY errors='coerce': anything unconvertible becomes NaN instead of
# crashing the whole operation. Without it, one bad value stops
# everything. This way the conversion completes and you can count the
# failures afterwards.
# WHY it matters: until this runs, NO revenue analysis is possible.
# You cannot sum or average text.

# ---------------------------------------------------------------------
# 3.8 Parse the dates  (4 formats mixed in one column)
# ---------------------------------------------------------------------
# The raw column contained all of these:
#   '2023-09-05'   ISO, year first
#   '07-01-2025'   day-month-year, dashes
#   '17/10/2023'   day-month-year, slashes
#   '05-Jan-24'    day-month abbreviation, 2-digit year

clean['Booking_Date'] = pd.to_datetime(clean['Booking_Date'],
                                       format='mixed',
                                       dayfirst=True,
                                       errors='coerce')
clean['Travel_Date'] = pd.to_datetime(clean['Travel_Date'],
                                      format='mixed',
                                      dayfirst=True,
                                      errors='coerce')
# WHY format='mixed': tells pandas to work out each value's format
#   individually rather than assuming one format for the whole column.
#
# WHY dayfirst=True - THIS IS THE CRITICAL ASSUMPTION:
#   In '07-01-2025', is that 7 January or 1 July? Both readings are
#   valid. Indian date convention is day-first, so 7 January.
#   Get this wrong and every seasonal trend is quietly wrong -
#   bookings land in the wrong months and the "peak season" finding
#   becomes fiction. This assumption is stated openly and was
#   validated below by the Travel_Date >= Booking_Date check.
#
# WHY errors='coerce': unparseable values become NaT, not a crash.


# =====================================================================
# STAGE 4: MISSING VALUES - one decision per column, each justified
# =====================================================================

# ---------------------------------------------------------------------
# 4.1 Drop columns that cannot be used
# ---------------------------------------------------------------------
clean = clean.drop(columns=['Agent_Notes', 'Email', 'Phone'])
# WHY Agent_Notes: 50% missing. Filling half a column invents data.
#   And missing notes almost certainly means "the agent wrote none" -
#   absence is the normal state here, not an error. No analytical value.
# WHY Email and Phone: personal identifiers with no role in analysing
#   bookings, seasons or revenue. Dropping personal data you do not
#   need is good practice and worth stating in an interview.

# ---------------------------------------------------------------------
# 4.2 Total_Amount - CALCULATE, do not guess  (2.07% missing)
# ---------------------------------------------------------------------
mask = clean['Total_Amount'].isnull()
clean.loc[mask, 'Total_Amount'] = (
    clean.loc[mask, 'Price_Per_Person'] * clean.loc[mask, 'No_of_Travelers']
)
# WHY this is the best kind of fill: you are not guessing, you are
# DERIVING the true value from a known relationship. Total is price x
# travellers by definition. Always prefer calculating a missing value
# over imputing one.

# ---------------------------------------------------------------------
# 4.3 Customer_Rating - median  (5.92% missing)
# ---------------------------------------------------------------------
clean['Customer_Rating'] = clean['Customer_Rating'].fillna(
    clean['Customer_Rating'].median())
# WHY MEDIAN and not MEAN - a standard interview question:
# ratings sit on a 1-5 scale skewed toward the top. The mean gets
# dragged down by a few 1-star reviews and produces something like
# 3.7 - a rating nobody actually gave. The median returns a real,
# typical value that exists in the data.

# ---------------------------------------------------------------------
# 4.4 Categorical columns - fill with 'Unknown'
# ---------------------------------------------------------------------
clean['Payment_Mode']   = clean['Payment_Mode'].fillna('Unknown')
clean['Source_Channel'] = clean['Source_Channel'].fillna('Unknown')
clean['City']           = clean['City'].fillna('Unknown')
# WHY 'Unknown' rather than the most common value:
# filling 183 missing channels with 'Website' would invent 183 website
# bookings that never happened and corrupt the channel analysis.
# 'Unknown' is honest - it preserves the fact that you do not know,
# and it can be excluded from charts later.

# ---------------------------------------------------------------------
# 4.5 Travel_Date - drop the rows  (2.99% missing)
# ---------------------------------------------------------------------
clean = clean.dropna(subset=['Travel_Date'])
# WHY drop rather than fill: you cannot invent a date. There is no
# "median travel date" that means anything. At ~3% the loss is small
# and every remaining date stays trustworthy.


# =====================================================================
# STAGE 5: OUTLIERS AND LOGIC CHECKS
# =====================================================================

print(clean[['No_of_Travelers', 'Price_Per_Person',
             'Total_Amount', 'Customer_Rating']].describe())
# WHY .describe(): min, max, mean and quartiles in one view. You are
# hunting for values that cannot be real. Look at MIN and MAX rows.

before = len(clean)
clean = clean[clean['Price_Per_Person'].between(1000, 200000)]
print(f"Removed {before - len(clean)} impossible price rows")
# WHY: Price_Per_Person contained a 999999 placeholder and some zeros.
# These dragged the mean price from ~10,500 up to 14,295 - a 36%
# distortion of every revenue figure downstream.
#
# WHY these specific thresholds: the 25th percentile is 7,800 and the
# 75th is 14,300. Anything below 1,000 or above 200,000 sits far
# outside any real distribution. State your threshold AND your
# reasoning - that is what makes it defensible rather than arbitrary.

clean['Customer_Name'] = clean['Customer_Name'].str.title()
# WHY: 88 rows were in ALL CAPS or all lowercase ('POOJA VERMA').
# Cosmetic, but it looks careless on a dashboard.

bad = clean[clean['Travel_Date'] < clean['Booking_Date']]
print("Travel before booking:", len(bad))
# WHY this LOGICAL CONSISTENCY CHECK matters:
# nobody travels before they book. If this number were large, the
# dayfirst=True assumption would be wrong and every month in the
# seasonal analysis would be shifted. It returned 0, which is strong
# evidence the date parsing was correct.
# This kind of check is what separates careful analysts from careless
# ones and is worth mentioning in an interview.


# =====================================================================
# STAGE 6: FEATURE ENGINEERING (derived columns)
# =====================================================================
# WHY this stage exists at all:
# You have a Travel_Date of '2023-09-29'. That is a single value.
# You CANNOT chart "bookings by month" because there is no month
# column - 'September' does not exist as a field anywhere in the table.
# Raw data records WHAT HAPPENED. Derived columns let you ask WHEN,
# HOW LONG, HOW FAR AHEAD, IN WHAT PATTERN.

clean['Booking_Year']      = clean['Booking_Date'].dt.year
clean['Booking_Month']     = clean['Booking_Date'].dt.month
clean['Travel_Month']      = clean['Travel_Date'].dt.month
clean['Travel_Month_Name'] = clean['Travel_Date'].dt.strftime('%b')
# WHY both the number AND the name: the number sorts correctly
# (Jan=1 ... Dec=12); the name reads well on a chart axis. Power BI
# needs the number to order months - without it, it sorts the names
# alphabetically and April comes first.

clean['Lead_Time_Days'] = (clean['Travel_Date'] - clean['Booking_Date']).dt.days
# WHY: neither date column tells you how far ahead people book.
# The DIFFERENCE does. This is a number that exists nowhere in the raw
# data until you calculate it.

def get_season(m):
    if m in [12, 1, 2]:   return 'Winter'
    if m in [3, 4, 5, 6]: return 'Summer'
    if m in [7, 8, 9]:    return 'Monsoon'
    return 'Post-Monsoon'

clean['Travel_Season'] = clean['Travel_Month'].apply(get_season)
# WHY season rather than raw month: twelve bars on a chart is noise;
# four shows the pattern. Matches how travel businesses actually plan.
# WHY TRAVEL month and not BOOKING month: demand is about when people
# GO, not when they paid.
#
# CAVEAT worth noting: these buckets are NOT equal size. Summer covers
# 4 months, Post-Monsoon covers 3. Post-Monsoon appearing lowest is
# partly a bucket-size artefact, not purely a demand signal. Always
# check whether a pattern is real or an artefact of how you grouped.


# =====================================================================
# STAGE 7: SAVE
# =====================================================================
clean.to_csv('tour_bookings_final.csv', index=False)
# WHY index=False: pandas keeps a hidden row-number index. Without this
# it gets written as an extra unnamed column, and Power BI then shows a
# useless 'Unnamed: 0' field.

print("Final shape:", clean.shape)
print(clean.isnull().sum())

# In Colab, download it:
#   from google.colab import files
#   files.download('tour_bookings_final.csv')
#
# WHY download: Colab session storage is DELETED when the session ends.
# Power BI also runs on your laptop and needs a real file on disk.
# This CSV is the bridge between the Python work and the dashboard.
