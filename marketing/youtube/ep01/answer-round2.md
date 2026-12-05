I checked the "Sales Register" sheet, which is the only sheet in the file. The header is in row 4, invoice data is in rows 5 to 25 (21 rows, INV-1040 to INV-1059), and the totals are in row 27. I did not change the file.

**1. Do the totals cover every row of data? No.**

| Cell | Formula | Range used | Data rows |
|---|---|---|---|
| D27 (Net) | `=SUM(D5:D24)` | D5:D24 | D5:D25 |
| E27 (GST) | `=SUM(E5:E24)` | E5:E24 | E5:E25 |
| F27 (Gross) | `=SUM(F5:F24)` | F5:F24 | F5:F25 |

All three totals stop at row 24, so the last invoice, row 25 (INV-1059, Tan Bros, 21 Oct), is left out. Its amounts are Net 1,675.00, GST 150.75 and Gross 1,825.75. Because of this the totals are understated by those amounts:
- Net shows 52,210.00. Over rows 5 to 25 it would be 53,885.00.
- GST shows 4,698.90. Over rows 5 to 25 it would be 4,849.65.
- Gross shows 57,408.90. Over rows 5 to 25 it would be 59,234.65. This figure still includes the F18 problem below.

The likely cause is that a row was added after the SUM formulas were written and the ranges were not extended.

**2. Has a formula cell been typed over with a fixed number? Yes, one cell: F18.**

Every other cell in column E has the formula `=ROUND(Dn*0.09,2)`, and every other cell in column F has `=Dn+En`. F18 (INV-1052, Ng & Co) holds the typed number 7258 instead of `=D18+E18`.

This is a problem for two reasons:
- **The value is wrong.** D18 + E18 = 6,200 + 558 = 6,758, so F18 overstates gross by exactly 500.00. That 500 also flows into the Gross total in F27.
- **It won't update.** If the net amount or GST in row 18 changes, F18 will stay the same.

I can't tell from the file whether the 500 difference is a typo (7258 instead of 6758) or a deliberate manual adjustment. Someone should check it against the actual invoice. As a fixed number, though, it does not match the row's own net plus GST.

Column D (Net) contains typed numbers in every row. That looks like input data rather than a formula column, so I didn't count it.

**3. Does any invoice number appear more than once? Yes: INV-1047.**

- A12: INV-1047, 2026-10-09, Kopi Corner, Net 1,890.00, GST 170.10, Gross 2,060.10
- A13: INV-1047, 2026-10-09, Kopi Corner, Net 1,890.00, GST 170.10, Gross 2,060.10

The two rows are identical. Both are inside the total ranges, so if this is a double entry, the totals count this invoice twice. That overstates them by 1,890.00 net, 170.10 GST and 2,060.10 gross. The numbers also run straight from INV-1047 to INV-1048 with nothing missing, which points towards a duplicate. However, I can't be certain from the spreadsheet alone. It is possible that two separate sales were made to Kopi Corner that day and one was given the wrong number. Please check it against the invoicing system before deleting either row.

**Summary of problems**
- D27, E27, F27: ranges stop at row 24 and miss row 25 (INV-1059).
- F18: a fixed number (7258) has replaced the formula, and it is 500 higher than D18+E18 (6758).
- A12 and A13: INV-1047 is entered twice with identical details, probably a duplicate (not confirmed).

As a result, none of the three totals can be relied on as they stand.
