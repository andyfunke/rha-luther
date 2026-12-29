# Print shop

Charge for monochrome sheets and colour pages separately. Add a handling charge once for nonempty orders. No page belongs to both counts.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Mono. `mono(pages)` pages must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Mono. `mono(pages)` bills 8 cents per started pair of monochrome pages.

R03 • Refusal 3 • Colour. `colour(count)` count must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R04 • Calculation 4 • Colour. `colour(count)` charges 30 cents per colour page.

R05 • Refusal 5 • Subtotal. `combine(black, rgb)` black must be an integer from 0 through 800 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R06 • Refusal 6 • Subtotal. `combine(black, rgb)` rgb must be an integer from 0 through 6000 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R07 • Calculation 7 • Subtotal. `combine(black, rgb)` adds both cent amounts.

R08 • Refusal 8 • Invoice. `due(subtotal)` subtotal must be an integer from 0 through 6800 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R09 • Calculation 9 • Invoice. `due(subtotal)` returns zero for an empty order.

R10 • Calculation 10 • Invoice. `due(subtotal)` adds 25 cents on nonempty orders.

R11 • Join 11 • ROOT. `due(combine(black, rgb))` is a required intermediate handoff in the complete ROOT expression below.

## Root acceptance

The complete call `due(combine(mono(pages), colour(count)))` returns the complete amount in cents.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `due(combine(mono(3), colour(2))) -> 101`
- `due(combine(mono(2), colour(2))) -> 93`
- `due(combine(mono(4), colour(2))) -> 101`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Mono | `mono(pages)` | Refusal | `type(pages) is not int or pages < 0 or pages > 200` | `ValueError` | `mono(-1) -> ValueError` | `mono(0) -> 0` | `mono(201) -> ValueError` | sig | - | `mono(pages)` pages must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Mono | `mono(pages)` | Calculation | - | `result = 8 * ceil(pages / 2)` | `mono(3) -> 16` | `mono(2) -> 8` | `mono(4) -> 16` | val | - | `mono(pages)` bills 8 cents per started pair of monochrome pages. |
| R03.1-Colour | `colour(count)` | Refusal | `type(count) is not int or count < 0 or count > 200` | `ValueError` | `colour(201) -> ValueError` | `colour(200) -> 6000` | `colour(-1) -> ValueError` | sig | - | `colour(count)` count must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R04.1-Colour | `colour(count)` | Calculation | - | `result = 30 * count` | `colour(1) -> 30` | `colour(2) -> 60` | `colour(0); colour(1) -> 30` | val | - | `colour(count)` charges 30 cents per colour page. |
| R05.1-Subtotal | `combine(black, rgb)` | Refusal | `type(black) is not int or black < 0 or black > 800` | `ValueError` | `combine(-1, 0) -> ValueError` | `combine(0, 0) -> 0` | `combine(801, 0) -> ValueError` | sig | - | `combine(black, rgb)` black must be an integer from 0 through 800 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R06.1-Subtotal | `combine(black, rgb)` | Refusal | `type(rgb) is not int or rgb < 0 or rgb > 6000` | `ValueError` | `combine(0, 6001) -> ValueError` | `combine(0, 6000) -> 6000` | `combine(0, -1) -> ValueError` | sig | - | `combine(black, rgb)` rgb must be an integer from 0 through 6000 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R07.1-Subtotal | `combine(black, rgb)` | Calculation | - | `result = black + rgb` | `combine(8, 30) -> 38` | `combine(8, 60) -> 68` | `combine(0, 38) -> 38` | val | - | `combine(black, rgb)` adds both cent amounts. |
| R08.1-Invoice | `due(subtotal)` | Refusal | `type(subtotal) is not int or subtotal < 0 or subtotal > 6800` | `ValueError` | `due(-1) -> ValueError` | `due(0) -> 0` | `due(6801) -> ValueError` | sig | - | `due(subtotal)` subtotal must be an integer from 0 through 6800 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R09.1-Invoice | `due(subtotal)` | Calculation | `subtotal == 0` | `result = 0` | `due(0) -> 0` | `due(1) -> 26` | `due(1); due(0) -> 0` | val | - | `due(subtotal)` returns zero for an empty order. |
| R10.1-Invoice | `due(subtotal)` | Calculation | otherwise | `result = subtotal + 25` | `due(38) -> 63` | `due(39) -> 64` | `due(0); due(38) -> 63` | val | - | `due(subtotal)` adds 25 cents on nonempty orders. |
| R11.1-ROOT | - | Join | - | `due(combine(black, rgb))` | `due(combine(8, 30)) -> 63` | `due(combine(8, 60)) -> 93` | `due(combine(38, 0)) -> 63` | val | - | `due(combine(black, rgb))` is a required intermediate handoff in the complete ROOT expression below. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Mono | mono.py | none ~ price monochrome sheets ~ R01 to R02 |
| Colour | colour.py | none ~ price colour pages ~ R03 to R04 |
| Subtotal | subtotal.py | Mono, Colour ~ combine independent charges ~ R05 to R07 |
| Invoice | invoice.py | Subtotal ~ apply one handling charge ~ R08 to R10 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| monoout | Mono | Subtotal | `mono(pages: int): int` |
| colourout | Colour | Subtotal | `colour(count: int): int` |
| subtotalout | Subtotal | Invoice | `combine(black: int, rgb: int): int` |
| invoiceout | Invoice | ROOT | `due(subtotal: int): int` |
