# Shift clock

Settle a shift in a repeating 24-hour rota. Equal clock times mean a zero shift. Breaks must fit in the shift.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Clock. `span(start, finish)` start must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Refusal 2 • Clock. `span(start, finish)` finish must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R03 • Calculation 3 • Clock. `span(start, finish)` wraps once at midnight when finish precedes start.

R04 • Calculation 4 • Clock. `span(start, finish)` otherwise returns the direct difference.

R05 • Refusal 5 • Breaks. `net(duration, rest)` duration must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R06 • Refusal 6 • Breaks. `net(duration, rest)` rest must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R07 • Refusal 7 • Breaks. `net(duration, rest)` raises ValueError for a break longer than the shift.

R08 • Calculation 8 • Breaks. `net(duration, rest)` returns minutes actually worked.

R09 • Refusal 9 • Blocks. `quarters(worked)` worked must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R10 • Calculation 10 • Blocks. `quarters(worked)` rounds worked minutes up to quarter hours.

R11 • Join 11 • ROOT. `quarters(net(duration, rest))` is a required intermediate handoff in the complete ROOT expression below.

## Root acceptance

The complete call `quarters(net(span(start, finish), rest))` subtracts the break before rounding.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `quarters(net(span(1430, 20), 14)) -> 2`
- `quarters(net(span(1430, 20), 15)) -> 1`
- `quarters(net(span(10, 40), 14)) -> 2`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Clock | `span(start, finish)` | Refusal | `type(start) is not int or start < 0 or start > 1439` | `ValueError` | `span(-1, 0) -> ValueError` | `span(0, 0) -> 0` | `span(1440, 0) -> ValueError` | sig | - | `span(start, finish)` start must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Clock | `span(start, finish)` | Refusal | `type(finish) is not int or finish < 0 or finish > 1439` | `ValueError` | `span(0, -1) -> ValueError` | `span(0, 0) -> 0` | `span(0, 1440) -> ValueError` | sig | - | `span(start, finish)` finish must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R03.1-Clock | `span(start, finish)` | Calculation | `finish < start` | `result = finish - start + 1440` | `span(1400, 10) -> 50` | `span(1400, 11) -> 51` | `span(1410, 20) -> 50` | val | - | `span(start, finish)` wraps once at midnight when finish precedes start. |
| R04.1-Clock | `span(start, finish)` | Calculation | otherwise | `result = finish - start` | `span(20, 20) -> 0` | `span(20, 21) -> 1` | `span(30, 30) -> 0` | val | - | `span(start, finish)` otherwise returns the direct difference. |
| R05.1-Breaks | `net(duration, rest)` | Refusal | `type(duration) is not int or duration < 0 or duration > 1439` | `ValueError` | `net(-1, 0) -> ValueError` | `net(0, 0) -> 0` | `net(1440, 0) -> ValueError` | sig | - | `net(duration, rest)` duration must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R06.1-Breaks | `net(duration, rest)` | Refusal | `type(rest) is not int or rest < 0 or rest > 1439` | `ValueError` | `net(4, -1) -> ValueError` | `net(4, 0) -> 4` | `net(4, True) -> ValueError` | sig | - | `net(duration, rest)` rest must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R07.1-Breaks | `net(duration, rest)` | Refusal | `rest > duration` | `ValueError` | `net(3, 4) -> ValueError` | `net(3, 3) -> 0` | `net(0, 1) -> ValueError` | sig | - | `net(duration, rest)` raises ValueError for a break longer than the shift. |
| R08.1-Breaks | `net(duration, rest)` | Calculation | - | `result = duration - rest` | `net(60, 10) -> 50` | `net(60, 11) -> 49` | `net(70, 20) -> 50` | val | - | `net(duration, rest)` returns minutes actually worked. |
| R09.1-Blocks | `quarters(worked)` | Refusal | `type(worked) is not int or worked < 0 or worked > 1439` | `ValueError` | `quarters(-1) -> ValueError` | `quarters(0) -> 0` | `quarters(1440) -> ValueError` | sig | - | `quarters(worked)` worked must be an integer from 0 through 1439 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R10.1-Blocks | `quarters(worked)` | Calculation | - | `result = ceil(worked / 15)` | `quarters(16) -> 2` | `quarters(15) -> 1` | `quarters(30) -> 2` | val | - | `quarters(worked)` rounds worked minutes up to quarter hours. |
| R11.1-ROOT | - | Join | - | `quarters(net(duration, rest))` | `quarters(net(30, 14)) -> 2` | `quarters(net(30, 15)) -> 1` | `quarters(net(20, 4)) -> 2` | val | - | `quarters(net(duration, rest))` is a required intermediate handoff in the complete ROOT expression below. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Clock | clock.py | none ~ resolve overnight duration ~ R01 to R04 |
| Breaks | breaks.py | Clock ~ remove recorded break ~ R05 to R08 |
| Blocks | blocks.py | Breaks ~ report started quarter hours ~ R09 to R10 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| clockout | Clock | Breaks | `span(start: int, finish: int): int` |
| breaksout | Breaks | Blocks | `net(duration: int, rest: int): int` |
| blocksout | Blocks | ROOT | `quarters(worked: int): int` |
