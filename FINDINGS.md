# Findings — Tour Booking Sales Analysis

**Dataset:** 1,711 bookings | 10 destinations | 5 package types | 6 booking channels
**Revenue analysed:** ₹5.40 crore (cancellations excluded)
**Overall cancellation rate:** 17.4%

---

## Headline conclusion

> **This business has a value problem, not a volume problem.**

Bookings are distributed remarkably evenly across destinations (109–150 per city). Revenue is not — it varies by 3.6×. The difference is almost entirely driven by **value per booking**, not by demand.

The implication: chasing more bookings is the wrong lever. Bookings are already spread evenly. The lever is *which* destinations get pushed and *what package* gets sold there.

---

## Finding 1 — Revenue varies 3.6× while bookings stay flat

*Charts: "Sum of Total_Amount by City" + "Average of Total_Amount by City"*

| City | Revenue | Bookings | Avg Value |
|---|---:|---:|---:|
| Andaman | ₹99.3 L | 142 | **₹69,952** |
| Leh | ₹80.8 L | 123 | **₹65,709** |
| Kerala | ₹68.8 L | 143 | ₹48,123 |
| Manali | ₹57.0 L | 150 | ₹38,028 |
| Goa | ₹43.8 L | 134 | ₹32,699 |
| Shimla | ₹40.4 L | **150** | ₹26,920 |
| Udaipur | ₹38.5 L | 144 | ₹26,762 |
| Jaipur | ₹34.1 L | 135 | ₹25,267 |
| Darjeeling | ₹32.9 L | 109 | ₹30,167 |
| Rishikesh | ₹27.4 L | 136 | ₹20,162 |

**What the pairing reveals:**

- **Shimla** — joint-highest bookings (150), but only 6th in revenue. Attracting volume at low value.
- **Leh** — fewest bookings of the top tier (123), yet 2nd in revenue. Each booking worth ₹65,709.
- **Andaman vs Rishikesh** — 3.5× difference in value per booking (₹69,952 vs ₹20,162), on near-identical booking counts.

**One additional Andaman booking is worth 3.5 Rishikesh bookings.**

**Recommended action:** shift marketing spend toward high-value destinations, or investigate why Shimla and Rishikesh bookings convert at such low value — is it package mix, group size, or discounting?

---

## Finding 2 — Volume and value pull in opposite directions

*Chart: "Sum of Total_Amount by Package_Type"*

| Package | Bookings | Revenue | Revenue/Booking | Avg Rating |
|---|---:|---:|---:|---:|
| Premium | 273 | ₹1.41 Cr | **₹51,653** | 3.57 |
| Honeymoon | 288 | ₹1.34 Cr | ₹46,581 | **3.72** |
| Deluxe | 259 | ₹1.02 Cr | ₹39,571 | 3.61 |
| Standard | 297 | ₹0.92 Cr | ₹31,032 | 3.61 |
| Budget | **297** | ₹0.71 Cr | **₹23,768** | 3.64 |

**Budget and Standard tie for the most bookings (297 each) — yet Budget earns half what Premium does.** Premium has 24 *fewer* bookings than Budget but generates ₹70 lakh *more* revenue. Revenue per booking is **2.2× higher**.

**Measured by booking count, Budget looks like the star. Measured by revenue, it is the weakest performer.** Which metric the business optimises for changes the entire strategy.

### The counterintuitive detail

**Premium has the lowest customer rating (3.57) while Budget has 3.64.** Customers paying the most are the least satisfied.

The likely mechanism is expectations: pay ₹51,000 and you expect flawless; pay ₹24,000 and you are forgiving. Whatever the cause, it is a commercial risk — **the highest-revenue segment is the least happy one**, and dissatisfied premium customers are expensive to lose.

**Recommended action:** audit Premium package delivery against what is promised at booking. A 0.15-point rating gap on the highest-value segment deserves investigation before it becomes churn.

---

## Finding 3 — Self-service channels convert more, but convert softer

*Not yet charted — recommended addition to the dashboard*

| Channel | Bookings | Cancellation Rate |
|---|---:|---:|
| Mobile App | 414 | **19.8%** |
| Website | 378 | 19.6% |
| Referral | 225 | 17.8% |
| Unknown | 163 | 17.8% |
| Walk-In | 194 | 16.0% |
| Travel Agent | 337 | **12.2%** |

**Travel Agent cancels 7.6 percentage points below Mobile App — roughly a 38% lower cancellation rate.**

**Sample size checked:** Travel Agent has 337 bookings, so 12.2% represents ~41 cancellations, not a handful. The finding is not a small-sample artefact.

**Interpretation:** agent bookings involve a conversation, a human relationship, and real commitment. App bookings take thirty seconds and are just as easy to abandon. Digital channels drive volume but produce softer commitments.

**Business implication:** if the company is pushing app bookings for volume, it is also buying a higher cancellation rate. Worth quantifying the lost revenue before deciding whether that trade is worthwhile — a booking that cancels costs marketing spend and blocks inventory while generating nothing.

**Recommended action:** test a deposit requirement or a confirmation touchpoint on app bookings to see whether commitment improves without suppressing volume.

---

## Finding 4 — Seasonal demand is flatter than expected

*Chart: "Sum of Total_Amount by Travel_Season"*

| Season | Bookings | Revenue |
|---|---:|---:|
| Summer (Mar–Jun) | 424 | ₹1.66 Cr |
| Monsoon (Jul–Sep) | 409 | ₹1.60 Cr |
| Winter (Dec–Feb) | 375 | ₹1.34 Cr |
| Post-Monsoon (Oct–Nov) | 206 | ₹0.81 Cr |

Summer leads, but **only 3.7% above Monsoon**. This is not a dramatic seasonal swing.

**Important caveat:** the buckets are not equal in size. Summer covers 4 months, Post-Monsoon only 2–3. **Post-Monsoon's apparent weakness is largely a bucket-size artefact, not a demand collapse.** Normalised per month, the gap narrows considerably.

**This matters:** presenting Post-Monsoon as a demand trough without noting the bucket-size issue would be a misleading finding. Always check whether a pattern is real or an artefact of how you grouped the data.

---

## Finding 5 — Lead time is flat (null result)

| Package | Avg Lead Time |
|---|---:|
| Budget | 51.4 days |
| Standard | 49.9 days |
| Premium | 48.3 days |
| Deluxe | 48.1 days |
| Honeymoon | 46.9 days |

**Overall:** median 50 days, range 5–90 days.

**Hypothesis tested:** that high-value packages (Honeymoon, Premium) would be booked further in advance than Budget, since they require more planning.

**Result: no.** Lead time is essentially flat across all package types — a 4.5-day spread across a ~50-day average is not a meaningful difference.

**Reported deliberately.** A null result is still a result, and dropping it because it was not interesting would misrepresent the analysis. There is no evidence here to support segment-specific campaign timing.

---

## Data caveats

1. **2023 and 2025 are partial years** in this dataset. The apparent 2024 peak (697 bookings vs ~505 in each surrounding year) is a **coverage artefact, not growth**. It must not be presented as a trend.
2. **`Unknown` appears as a category** in City, Payment_Mode and Source_Channel — these are honest placeholders for missing data, not real values. Filter them out of presentation charts or label them clearly.
3. **~7% of raw rows were removed** during cleaning, almost entirely rows with a missing `Travel_Date` (which cannot be imputed) plus 12 rows with placeholder prices.
4. **Cancellations are excluded from all revenue figures** but retained for the cancellation-rate analysis.

---

## Summary for a stakeholder

The business is acquiring customers evenly across destinations but monetising them very unevenly. Andaman and Leh generate 2–3× the value per booking that Rishikesh and Shimla do, on similar booking volumes. Premium packages earn 2.2× per booking versus Budget yet score lowest on satisfaction, which is a retention risk on the most valuable segment. Digital channels drive the highest volume but cancel at nearly double the rate of agent-assisted bookings.

**The opportunity is not more bookings. It is better bookings.**
