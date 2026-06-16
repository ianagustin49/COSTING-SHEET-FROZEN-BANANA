# 🍌 Frozen Banana Business — Costing Sheet

A ready-to-use costing sheet (in **Philippine Peso ₱**) that tells you the **true cost of one
frozen banana** and helps you set a **profitable price**. All numbers are realistic
**placeholders** — replace the shaded/editable cells with your real supplier prices and
everything recalculates automatically.

## Files

| File | What it is |
|------|------------|
| **`Costing-Sheet-Frozen-Banana.xlsx`** | Main workbook — 5 tabs with live formulas. Open in Excel or Google Sheets. |
| **`Costing-Sheet-Frozen-Banana.csv`** | Same thing as one flat sheet. Import into Google Sheets if you prefer CSV. |
| `generate_costing_sheet.py` | The script that builds both files (run it to regenerate after big changes). |

> **Tip:** In the `.xlsx`, **yellow cells = EDIT ME** (your numbers). Every other cell is a
> formula that recalculates on its own. Just change a yellow cell and watch the totals update.

## How to use it (3 steps)

1. Open `Costing-Sheet-Frozen-Banana.xlsx`.
2. Go through the **yellow cells** and type in your real prices (pack price, units per pack,
   monthly bills, etc.).
3. Read your results: **Total Cost** tab (cost per banana) and **Pricing & Profit** tab
   (suggested price, profit, break-even).

## What's inside (the 5 tabs)

### 1. Direct Materials — cost *per piece*
Everything that physically goes into one banana. You enter the **pack price** and **how many
pieces a pack makes**, and it computes the cost per banana.

- Banana, Bamboo stick, Quick-melt chocolate, Toppings, Banana cup/container *(your list)*
- **Added:** takeout bag, napkin/tissue, label/sticker, wax/parchment paper

### 2. Overhead — monthly costs split per piece
Running costs that aren't a single ingredient. Enter them **per month**; the sheet divides by
your estimated monthly volume to get a fair share per banana.

- **Transportation** *(your list — it's a recurring cost, so it lives here)*
- **Added:** LPG/gas for melting chocolate, electricity (freezer + melting), water, ice for the
  selling cooler, gloves & hairnet, cleaning supplies, rent/stall space, labor / your own salary,
  business permits (DTI, barangay, sanitary/health card — spread monthly), marketing/signage, and
  a miscellaneous/contingency buffer.

### 3. Total Cost — the headline number
Materials + overhead + a **spoilage/wastage allowance** (default 5%) = **TOTAL COST PER BANANA**.

### 4. Pricing & Profit
Set your **markup** or **selling price** and see **profit per banana**, **margin %**, a
**daily/monthly profit projection**, and your **break-even** (how many pieces a month you must
sell to cover fixed costs).

### 5. Startup Costs — one-time investment
Freezer, double boiler, selling cooler, utensils, cart/table, signage, initial permits, and a
starting inventory buffer — plus an estimated **payback period** in months.

## Example result (with the placeholder numbers)

| Metric | Value |
|--------|-------|
| Material cost per banana | ~₱16.51 |
| Overhead share per banana | ~₱8.17 |
| **Total cost per banana** | **~₱25.51** |
| Selling price (example) | ₱30.00 |
| Profit per banana | ~₱4.49 (15% margin) |
| Break-even | ~1,007 pcs/month |
| Startup capital | ~₱24,400 (≈3.5-month payback) |

*These are illustrative placeholders, not financial advice — swap in your real numbers.*

## Regenerating the files

```bash
pip install openpyxl
python3 generate_costing_sheet.py
```

To change the starting placeholder values or add/remove cost lines, edit the `MATERIALS`,
`OVERHEAD`, or `STARTUP` lists near the top of `generate_costing_sheet.py` and re-run it.
