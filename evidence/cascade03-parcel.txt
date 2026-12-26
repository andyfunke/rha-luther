# Parcel console

Bill the larger of scale weight and dimensional weight. Convert cubic centimetres into billable kilograms exactly once.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Volume. `bulk(cc)` cc must be an integer from 0 through 50000 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Volume. `bulk(cc)` allows 5000 cubic centimetres per kilogram, rounding up.

R03 • Refusal 3 • Mass. `heavier(measured, dimensional)` measured must be an integer from 1 through 20 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R04 • Refusal 4 • Mass. `heavier(measured, dimensional)` dimensional must be an integer from 0 through 10 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R05 • Calculation 5 • Mass. `heavier(measured, dimensional)` chooses the greater weight.

R06 • Refusal 6 • Postage. `postage(kg)` kg must be an integer from 1 through 20 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R07 • Calculation 7 • Postage. `postage(kg)` adds a flat 300 cents to 75 cents per kilogram.

R08 • Join 8 • ROOT. `postage(heavier(measured, dimensional))` is a required intermediate handoff in the complete ROOT expression below.

## Root acceptance

The complete call `postage(heavier(measured, bulk(cc)))` quotes cents from measured kilograms and volume.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `postage(heavier(1, bulk(5001))) -> 450`
- `postage(heavier(1, bulk(5000))) -> 375`
- `postage(heavier(2, bulk(0))) -> 450`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Volume | `bulk(cc)` | Refusal | `type(cc) is not int or cc < 0 or cc > 50000` | `ValueError` | `bulk(50001) -> ValueError` | `bulk(50000) -> 10` | `bulk(-1) -> ValueError` | sig | - | `bulk(cc)` cc must be an integer from 0 through 50000 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Volume | `bulk(cc)` | Calculation | - | `result = ceil(cc / 5000)` | `bulk(5001) -> 2` | `bulk(5000) -> 1` | `bulk(8000) -> 2` | val | - | `bulk(cc)` allows 5000 cubic centimetres per kilogram, rounding up. |
| R03.1-Mass | `heavier(measured, dimensional)` | Refusal | `type(measured) is not int or measured < 1 or measured > 20` | `ValueError` | `heavier(0, 1) -> ValueError` | `heavier(1, 1) -> 1` | `heavier(21, 2) -> ValueError` | sig | - | `heavier(measured, dimensional)` measured must be an integer from 1 through 20 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R04.1-Mass | `heavier(measured, dimensional)` | Refusal | `type(dimensional) is not int or dimensional < 0 or dimensional > 10` | `ValueError` | `heavier(1, 11) -> ValueError` | `heavier(1, 10) -> 10` | `heavier(1, -1) -> ValueError` | sig | - | `heavier(measured, dimensional)` dimensional must be an integer from 0 through 10 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R05.1-Mass | `heavier(measured, dimensional)` | Calculation | - | `result = max(measured, dimensional)` | `heavier(3, 1) -> 3` | `heavier(3, 4) -> 4` | `heavier(1, 3) -> 3` | val | - | `heavier(measured, dimensional)` chooses the greater weight. |
| R06.1-Postage | `postage(kg)` | Refusal | `type(kg) is not int or kg < 1 or kg > 20` | `ValueError` | `postage(0) -> ValueError` | `postage(1) -> 375` | `postage(21) -> ValueError` | sig | - | `postage(kg)` kg must be an integer from 1 through 20 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R07.1-Postage | `postage(kg)` | Calculation | - | `result = 300 + 75 * kg` | `postage(2) -> 450` | `postage(3) -> 525` | `postage(3); postage(2) -> 450` | val | - | `postage(kg)` adds a flat 300 cents to 75 cents per kilogram. |
| R08.1-ROOT | - | Join | - | `postage(heavier(measured, dimensional))` | `postage(heavier(2, 3)) -> 525` | `postage(heavier(2, 2)) -> 450` | `postage(heavier(3, 1)) -> 525` | val | - | `postage(heavier(measured, dimensional))` is a required intermediate handoff in the complete ROOT expression below. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Volume | volume.py | none ~ convert volume to kilograms ~ R01 to R02 |
| Mass | mass.py | Volume ~ select billable kilograms ~ R03 to R05 |
| Postage | postage.py | Mass ~ quote one parcel ~ R06 to R07 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| volumeout | Volume | Mass | `bulk(cc: int): int` |
| massout | Mass | Postage | `heavier(measured: int, dimensional: int): int` |
| postageout | Postage | ROOT | `postage(kg: int): int` |
