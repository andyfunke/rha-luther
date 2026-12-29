# Activity chart

Return the top pixel of a bar in a small activity chart. A selection switches between two scales. Recompute the position even when the count is unchanged. The canvas origin is at the top.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Scale. `scale(view)` view must be an integer from 0 through 1 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Scale. `scale(view)` uses a maximum of 100 in view zero and 200 in view one.

R03 • Refusal 3 • Sample. `sample(base, extra)` base must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R04 • Refusal 4 • Sample. `sample(base, extra)` extra must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R05 • Calculation 5 • Sample. `sample(base, extra)` adds the new arrivals to the earlier count.

R06 • Refusal 6 • Bar. `height(total, peak)` total must be an integer from 0 through 400 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R07 • Refusal 7 • Bar. `height(total, peak)` peak must be an integer from 100 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R08 • Calculation 8 • Bar. `height(total, peak)` floors proportional height in pixels and saturates at 100.

R09 • Refusal 9 • Canvas. `top(pixels)` pixels must be an integer from 0 through 100 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R10 • Calculation 10 • Canvas. `top(pixels)` uses the baseline y=110 and a top margin of ten pixels.

R11 • Join 11 • ROOT. `top(height(total, peak))` is a required intermediate handoff in the complete ROOT expression below.

## Root acceptance

The complete call `top(height(sample(base, extra), scale(view)))` uses the selected scale for the very same sample.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `top(height(sample(30, 20), scale(0))) -> 60`
- `top(height(sample(30, 20), scale(1))) -> 85`
- `top(height(sample(25, 25), scale(0))) -> 60`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Scale | `scale(view)` | Refusal | `type(view) is not int or view < 0 or view > 1` | `ValueError` | `scale(-1) -> ValueError` | `scale(0) -> 100` | `scale(2) -> ValueError` | sig | - | `scale(view)` view must be an integer from 0 through 1 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Scale | `scale(view)` | Calculation | - | `result = 100 + 100 * view` | `scale(1) -> 200` | `scale(0) -> 100` | `scale(0); scale(1) -> 200` | val | - | `scale(view)` uses a maximum of 100 in view zero and 200 in view one. |
| R03.1-Sample | `sample(base, extra)` | Refusal | `type(base) is not int or base < 0 or base > 200` | `ValueError` | `sample(-1, 0) -> ValueError` | `sample(0, 0) -> 0` | `sample(201, 0) -> ValueError` | sig | - | `sample(base, extra)` base must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R04.1-Sample | `sample(base, extra)` | Refusal | `type(extra) is not int or extra < 0 or extra > 200` | `ValueError` | `sample(1, -1) -> ValueError` | `sample(1, 0) -> 1` | `sample(1, 201) -> ValueError` | sig | - | `sample(base, extra)` extra must be an integer from 0 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R05.1-Sample | `sample(base, extra)` | Calculation | - | `result = base + extra` | `sample(10, 15) -> 25` | `sample(10, 14) -> 24` | `sample(25, 0) -> 25` | val | - | `sample(base, extra)` adds the new arrivals to the earlier count. |
| R06.1-Bar | `height(total, peak)` | Refusal | `type(total) is not int or total < 0 or total > 400` | `ValueError` | `height(-1, 100) -> ValueError` | `height(0, 100) -> 0` | `height(401, 100) -> ValueError` | sig | - | `height(total, peak)` total must be an integer from 0 through 400 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R07.1-Bar | `height(total, peak)` | Refusal | `type(peak) is not int or peak < 100 or peak > 200` | `ValueError` | `height(1, 99) -> ValueError` | `height(1, 100) -> 1` | `height(1, 201) -> ValueError` | sig | - | `height(total, peak)` peak must be an integer from 100 through 200 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R08.1-Bar | `height(total, peak)` | Calculation | - | `result = min(100, (100 * total) // peak)` | `height(51, 200) -> 25` | `height(52, 200) -> 26` | `height(50, 200) -> 25` | val | - | `height(total, peak)` floors proportional height in pixels and saturates at 100. |
| R09.1-Canvas | `top(pixels)` | Refusal | `type(pixels) is not int or pixels < 0 or pixels > 100` | `ValueError` | `top(-1) -> ValueError` | `top(0) -> 110` | `top(101) -> ValueError` | sig | - | `top(pixels)` pixels must be an integer from 0 through 100 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R10.1-Canvas | `top(pixels)` | Calculation | - | `result = 110 - pixels` | `top(25) -> 85` | `top(26) -> 84` | `top(0); top(25) -> 85` | val | - | `top(pixels)` uses the baseline y=110 and a top margin of ten pixels. |
| R11.1-ROOT | - | Join | - | `top(height(total, peak))` | `top(height(50, 100)) -> 60` | `top(height(50, 200)) -> 85` | `top(height(100, 200)) -> 60` | val | - | `top(height(total, peak))` is a required intermediate handoff in the complete ROOT expression below. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Scale | scale.py | none ~ select maximum ~ R01 to R02 |
| Sample | sample.py | none ~ read current total ~ R03 to R05 |
| Bar | bar.py | Scale, Sample ~ project count into height ~ R06 to R08 |
| Canvas | canvas.py | Bar ~ invert into screen coordinates ~ R09 to R10 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| scaleout | Scale | Bar | `scale(view: int): int` |
| sampleout | Sample | Bar | `sample(base: int, extra: int): int` |
| barout | Bar | Canvas | `height(total: int, peak: int): int` |
| canvasout | Canvas | ROOT | `top(pixels: int): int` |
