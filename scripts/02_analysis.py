"""
TOUR BOOKING SALES ANALYSIS - EXPLORATORY DATA ANALYSIS
=======================================================
Run this on tour_bookings_final.csv (the cleaned, feature-engineered file).

Each analysis below has a WHY comment explaining what question it
answers and what the result means for the business.
"""

import pandas as pd
import numpy as np

clean = pd.read_csv('tour_bookings_final.csv')
clean['Booking_Date'] = pd.to_datetime(clean['Booking_Date'])
clean['Travel_Date']  = pd.to_datetime(clean['Travel_Date'])
# WHY re-parse: saving to CSV turns dates back into text. Every time
# you reload a file, dates come back as strings. Easy to forget.


# =====================================================================
# THE SINGLE MOST IMPORTANT LINE IN THIS FILE
# =====================================================================
valid = clean[clean['Booking_Status'] != 'Cancelled']
# WHY exclude cancellations from revenue analysis:
# a cancelled booking generated NO revenue. Including them inflates
# every city and package total and produces a number no finance team
# would recognise. This one line is the difference between a credible
# analysis and a naive one.
#
# NOTE: cancellations are still used below for the cancellation-rate
# analysis - there we WANT them. Use the right dataset per question.


# =====================================================================
# 1. HEADLINE NUMBERS
# =====================================================================
print("Total bookings:      ", len(clean))
print("Valid bookings:      ", len(valid))
print("Total revenue:       ", valid['Total_Amount'].sum())
print("Avg booking value:   ", round(valid['Total_Amount'].mean()))
print("Cancellation rate:   ", round((clean['Booking_Status']=='Cancelled').mean()*100,1), "%")
print("Avg customer rating: ", round(clean['Customer_Rating'].mean(),2))


# =====================================================================
# 2. REVENUE BY CITY  --  the strongest finding
# =====================================================================
city = (valid.groupby('City')['Total_Amount']
        .agg(['sum','count','mean']).round(0)
        .sort_values('sum', ascending=False))
print(city)
# WHY request sum, count AND mean together:
# looking at total revenue alone is misleading. The three columns side
# by side reveal the real story:
#   - bookings (count) are nearly FLAT across cities: 109 to 150
#   - revenue (sum) varies by 3.6x: Andaman 99L vs Rishikesh 27L
#   - therefore the difference is NOT demand, it is VALUE PER BOOKING
#
# Shimla is the clearest case: joint-highest bookings (150) but only
# 6th in revenue. High volume, low value.
# Leh is the mirror image: fewest bookings of the top tier (123) but
# 2nd in revenue, because each booking is worth 65,709.


# =====================================================================
# 3. PACKAGE PERFORMANCE
# =====================================================================
pkg = (valid.groupby('Package_Type')
       .agg(bookings=('Booking_ID','count'),
            revenue=('Total_Amount','sum'),
            avg_rating=('Customer_Rating','mean'))
       .round(2).sort_values('revenue', ascending=False))
pkg['revenue_per_booking'] = (pkg['revenue']/pkg['bookings']).round(0)
print(pkg)
# WHY combine bookings, revenue AND rating in one table:
# Budget and Standard tie for the MOST bookings (297 each) but Budget
# earns half what Premium does. Premium has 24 FEWER bookings than
# Budget yet generates 70 lakh MORE revenue.
#
# The counterintuitive detail: Premium has the LOWEST rating (3.57)
# while Budget has 3.64. The customers paying most are the least
# satisfied. Likely an expectations effect - pay 50,000 and you expect
# flawless; pay 24,000 and you are forgiving. Either way it is a risk:
# the highest-revenue segment is the least happy one.


# =====================================================================
# 4. CANCELLATION RATE BY CHANNEL
# =====================================================================
rate = (clean.groupby('Source_Channel')['Booking_Status']
        .apply(lambda s: (s=='Cancelled').mean()*100).round(1)
        .sort_values(ascending=False))
counts = clean.groupby('Source_Channel').size()
print(pd.DataFrame({'cancel_rate_pct': rate, 'bookings': counts}))
# WHY check the COUNTS alongside the rate - this is the discipline
# that stops you reporting noise as a finding:
# if Travel Agent had only 40 bookings, 12.2% would be 5 cancellations
# and the gap could be random. It has 337 bookings, so the finding
# holds. ALWAYS check sample size before trusting a rate.
#
# Result: Travel Agent 12.2% vs Mobile App 19.8% - a 7.6 point gap,
# roughly 38% lower. Agent bookings involve a conversation and real
# commitment; app bookings take thirty seconds and are just as easy to
# abandon. Self-service channels convert MORE but convert SOFTER.


# =====================================================================
# 5. SEASONAL DEMAND
# =====================================================================
season = valid.groupby('Travel_Season')['Total_Amount'].agg(['sum','count'])
print(season)

monthly = valid.groupby('Travel_Month').size()
print(monthly)
# WHY also look at raw months, not just seasons:
# the season buckets are NOT equal size (Summer = 4 months,
# Post-Monsoon = 3). Post-Monsoon appearing lowest is partly a
# bucket-size artefact. Twelve equal monthly buckets give the honest
# picture. Asking "is this pattern real or an artefact of my grouping?"
# is exactly the kind of reasoning interviewers listen for.


# =====================================================================
# 6. LEAD TIME  --  a NULL result, reported honestly
# =====================================================================
print(clean['Lead_Time_Days'].describe())
print(clean.groupby('Package_Type')['Lead_Time_Days'].mean().round(1))
# WHY report this even though it found nothing:
# lead time is essentially FLAT across package types (46.9 to 51.4
# days). The hypothesis was that Honeymoon buyers plan further ahead
# than Budget buyers. They do not.
#
# A null result is still a result. Reporting it honestly - rather than
# quietly dropping it because it was not interesting - is a mark of
# analytical integrity, and interviewers notice.


# =====================================================================
# 7. YEAR-ON-YEAR
# =====================================================================
print(clean.groupby('Booking_Year').size())
# CAVEAT: 2023 and 2025 are partial years in this dataset, so the
# apparent 2024 peak is a coverage artefact, not growth. Do not
# present this as a trend without saying so.
