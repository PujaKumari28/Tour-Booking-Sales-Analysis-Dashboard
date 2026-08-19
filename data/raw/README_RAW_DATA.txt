RAW DATA - ACTION NEEDED
========================

Your original raw file is on YOUR laptop, not in this package.
It was never uploaded during our session, so it could not be included.

TO COMPLETE THIS FOLDER:
Copy your original raw booking CSV into this folder before
publishing to GitHub.

The raw file has 16 columns:
  Booking_ID, Customer_Name, Email, Phone, City, Package_Type,
  Booking_Date, Travel_Date, No_of_Travelers, Price_Per_Person,
  Total_Amount, Payment_Mode, Booking_Status, Customer_Rating,
  Source_Channel, Agent_Notes

WHY THIS MATTERS:
Without the raw file, nobody can rerun your cleaning script and
verify your work. Reproducibility is the point of separating
raw from processed data - and it is the first thing a technical
reviewer checks.

PRIVACY NOTE:
The raw file contains Email and Phone columns. Before publishing
publicly on GitHub, consider removing those two columns from the
raw file as well - the cleaning script drops them anyway, so no
analysis depends on them.
