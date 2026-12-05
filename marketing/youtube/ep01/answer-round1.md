I went through every row and formula. There are three real errors. Together they put all three totals out.

**1. Duplicate entry: INV-1047 appears twice (rows 12 and 13).**
Both rows are Kopi Corner, 2026-10-09, S$1,890.00 net. The invoice number repeats, so this is almost certainly the same sale entered twice. That adds S$1,890.00 net, S$170.10 GST and S$2,060.10 gross that shouldn't be there. Please check against your invoice records before you delete it.

**2. F18 (INV-1052, Ng & Co) has a typed number instead of a formula.**
Every other Gross cell is `=D+E`, but F18 holds a fixed 7,258.00. The correct gross is 6,200.00 + 558.00 = **6,758.00**, so this row is S$500 too high. It also means the row's Net + GST no longer adds up to its Gross. Replace it with `=D18+E18`.

**3. The TOTAL row leaves out the last invoice.**
D27:F27 use `SUM(D5:D24)` and so on, but the data runs to row 25. INV-1059 (Tan Bros, S$1,675.00 net, S$150.75 GST, S$1,825.75 gross) isn't counted. Change the ranges to `D5:D25`, `E5:E25` and `F5:F25`. This kind of error usually happens when a row is added below the original range.

**Effect on the totals (after fixing all three and removing the duplicate):**

| | Currently shows | Should be |
|---|---|---|
| Net | 52,210.00 | **51,995.00** |
| GST 9% | 4,698.90 | **4,679.55** |
| Gross | 57,408.90 | **56,674.55** |

At the moment Net + GST (56,908.90) doesn't even equal the Gross total. That gap is the S$500 from F18.

**What's fine:** every GST formula is correct (`ROUND(Net×9%, 2)`), the other Gross formulas are correct, and the invoice numbers run 1040–1059 without gaps.

**Minor:** the dates in column B are stored as text, not real dates. They look right, but they won't sort or filter as dates or work in date formulas. Convert them if you plan to do any of that.
