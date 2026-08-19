# Next Steps

## 1. Add your raw data file
See `data/raw/README_RAW_DATA.txt`. Copy your original CSV there.
Remove the `Email` and `Phone` columns first if publishing publicly.

## 2. Add your Colab notebook
Download from Colab: **File → Download → Download .ipynb**
Save it into `notebooks/` as `01_data_cleaning.ipynb`.

The notebook is what a technical reviewer reads first — it shows your
working, not just your conclusions.

## 3. Fix the three dashboard issues

**Month sort order** (currently Aug, Jul, Dec, May...)
- Click `Travel_Month_Name` in the Data pane
- Ribbon → **Column tools** → **Sort by Column** → choose `Travel_Month`
- *Why:* Power BI sorts text alphabetically unless told otherwise

**Remove `Booking_ID` from the month chart legend**
- Click the month chart
- In the Visualizations pane, find the **Legend** box
- Drag `Booking_ID` out of it (keep it in Values as a count)
- *Why:* it is currently splitting each month into ~50 coloured
  segments, one per booking, which carries no information

**Filter out `Unknown`**
- Click a chart → in the Filters pane, find `City`
- Untick `Unknown`
- *Why:* it is a placeholder for missing data, not a destination

## 4. Add a cancellation-rate chart
Finding 3 has no visual yet. Build:
- Clustered bar chart
- Axis: `Source_Channel`
- Values: `Booking_Status` → set to **Count**
- Filter: `Booking_Status` is `Cancelled`

Or create a measure for the true percentage:
```
Cancellation Rate =
DIVIDE(
    CALCULATE(COUNTROWS('tour_bookings_final'),
              'tour_bookings_final'[Booking_Status] = "Cancelled"),
    COUNTROWS('tour_bookings_final')
) * 100
```

## 5. Add KPI cards across the top
Insert → Card, four of them:
- Total Revenue (Sum of Total_Amount)
- Total Bookings (Count of Booking_ID)
- Avg Booking Value (Average of Total_Amount)
- Cancellation Rate (the measure above)

*Why:* every dashboard a manager actually uses opens with headline
numbers. They answer "how are we doing?" in one glance.

## 6. Add text boxes stating the findings
Next to each chart, Insert → Text box, and write the conclusion:

> "Shimla: joint-highest bookings, 6th in revenue — high volume, low value."

*Why this is the highest-value thing you can add:* most beginner
dashboards show numbers and leave interpretation to the viewer.
Stating the conclusion is what an analyst is paid for.

## 7. Publish to GitHub
- Create a repo named `tour-booking-analysis`
- Upload this whole folder
- `README.md` displays automatically on the repo homepage

## 8. Prepare for interview questions

Be ready for these — the answers are all in `README.md`:

- *"Why did you use median instead of mean for ratings?"*
- *"How did you handle the mixed date formats, and how do you know
  day-first was correct?"*
- *"How much data did you lose during cleaning, and why?"*
- *"What would you do differently with more time?"*
- *"Which finding would you act on first, and why?"*

One more, which is worth thinking about now: your resume states
these projects improved recommendations by 18%. Be ready to either
substantiate that figure or soften the wording. Interviewers do ask
where specific numbers came from.
