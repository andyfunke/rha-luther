# Duplex desk

Price one two-sided print job by physical sheet. A blank order is allowed.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Sheets. `sheets(pages)` pages must be an integer from 0 through 500 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Sheets. `sheets(pages)` uses two pages per sheet, rounding a partial sheet up.

R03 • Refusal 3 • Ink. `ink(units)` units must be an integer from 0 through 250 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R04 • Calculation 4 • Ink. `ink(units)` charges 7 cents per sheet.

R05 • Join 5 • ROOT. `ink(sheets(pages))` returns the total in cents for one order.

## Root acceptance

The complete call `ink(sheets(pages))` returns the total in cents for one order.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `ink(sheets(3)) -> 14`
- `ink(sheets(2)) -> 7`
- `ink(sheets(4)) -> 14`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Sheets | `sheets(pages)` | Refusal | `type(pages) is not int or pages < 0 or pages > 500` | `ValueError` | `sheets(501) -> ValueError` | `sheets(500) -> 250` | `sheets(True) -> ValueError` | sig | - | `sheets(pages)` pages must be an integer from 0 through 500 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Sheets | `sheets(pages)` | Calculation | - | `result = ceil(pages / 2)` | `sheets(3) -> 2` | `sheets(2) -> 1` | `sheets(4) -> 2` | val | - | `sheets(pages)` uses two pages per sheet, rounding a partial sheet up. |
| R03.1-Ink | `ink(units)` | Refusal | `type(units) is not int or units < 0 or units > 250` | `ValueError` | `ink(-1) -> ValueError` | `ink(0) -> 0` | `ink(251) -> ValueError` | sig | - | `ink(units)` units must be an integer from 0 through 250 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R04.1-Ink | `ink(units)` | Calculation | - | `result = units * 7` | `ink(2) -> 14` | `ink(1) -> 7` | `ink(1); ink(2) -> 14` | val | - | `ink(units)` charges 7 cents per sheet. |
| R05.1-ROOT | - | Join | - | `ink(sheets(pages))` | `ink(sheets(3)) -> 14` | `ink(sheets(2)) -> 7` | `ink(sheets(4)) -> 14` | val | - | `ink(sheets(pages))` returns the total in cents for one order. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Sheets | sheets.py | none ~ count two-sided sheets ~ R01 to R02 |
| Ink | ink.py | Sheets ~ price physical sheets ~ R03 to R04 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| sheetsout | Sheets | Ink | `sheets(pages: int): int` |
| inkout | Ink | ROOT | `ink(units: int): int` |
