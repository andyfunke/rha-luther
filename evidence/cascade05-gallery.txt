# Gallery wall

Project image sizes onto a thumbnail strip. Fit the width into a 160 px cell, centre it, and calculate the right boundary exclusive of the last pixel.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Fit. `fit(width)` width must be an integer from 1 through 4096 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Fit. `fit(width)` preserves smaller widths and clips larger widths at 160 pixels.

R03 • Refusal 3 • Inset. `inset(px)` px must be an integer from 1 through 160 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R04 • Calculation 4 • Inset. `inset(px)` puts any spare odd pixel on the right.

R05 • Refusal 5 • Edge. `right(left, size)` left must be an integer from 0 through 79 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R06 • Refusal 6 • Edge. `right(left, size)` size must be an integer from 1 through 160 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R07 • Calculation 7 • Edge. `right(left, size)` adds the fitted width to its left inset without subtracting one.

R08 • Join 8 • ROOT. `inset(fit(width))` is a required intermediate handoff in the complete ROOT expression below.

## Root acceptance

The complete call `right(inset(fit(width)), fit(width))` passes the same fitted width to both uses.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `right(inset(fit(99)), fit(99)) -> 129`
- `right(inset(fit(100)), fit(100)) -> 130`
- `right(inset(fit(98)), fit(98)) -> 129`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Fit | `fit(width)` | Refusal | `type(width) is not int or width < 1 or width > 4096` | `ValueError` | `fit(0) -> ValueError` | `fit(1) -> 1` | `fit(4097) -> ValueError` | sig | - | `fit(width)` width must be an integer from 1 through 4096 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Fit | `fit(width)` | Calculation | - | `result = min(width, 160)` | `fit(200) -> 160` | `fit(159) -> 159` | `fit(160) -> 160` | val | - | `fit(width)` preserves smaller widths and clips larger widths at 160 pixels. |
| R03.1-Inset | `inset(px)` | Refusal | `type(px) is not int or px < 1 or px > 160` | `ValueError` | `inset(0) -> ValueError` | `inset(1) -> 79` | `inset(161) -> ValueError` | sig | - | `inset(px)` px must be an integer from 1 through 160 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R04.1-Inset | `inset(px)` | Calculation | - | `result = (160 - px) // 2` | `inset(99) -> 30` | `inset(98) -> 31` | `inset(100) -> 30` | val | - | `inset(px)` puts any spare odd pixel on the right. |
| R05.1-Edge | `right(left, size)` | Refusal | `type(left) is not int or left < 0 or left > 79` | `ValueError` | `right(-1, 2) -> ValueError` | `right(0, 2) -> 2` | `right(80, 2) -> ValueError` | sig | - | `right(left, size)` left must be an integer from 0 through 79 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R06.1-Edge | `right(left, size)` | Refusal | `type(size) is not int or size < 1 or size > 160` | `ValueError` | `right(1, 0) -> ValueError` | `right(1, 1) -> 2` | `right(1, 161) -> ValueError` | sig | - | `right(left, size)` size must be an integer from 1 through 160 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R07.1-Edge | `right(left, size)` | Calculation | - | `result = left + size` | `right(30, 99) -> 129` | `right(30, 100) -> 130` | `right(29, 100) -> 129` | val | - | `right(left, size)` adds the fitted width to its left inset without subtracting one. |
| R08.1-ROOT | - | Join | - | `inset(fit(width))` | `inset(fit(100)) -> 30` | `inset(fit(101)) -> 29` | `inset(fit(99)) -> 30` | val | - | `inset(fit(width))` is a required intermediate handoff in the complete ROOT expression below. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Fit | fit.py | none ~ clamp image width ~ R01 to R02 |
| Inset | inset.py | Fit ~ compute left padding ~ R03 to R04 |
| Edge | edge.py | Fit, Inset ~ project right boundary ~ R05 to R07 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| fitout | Fit | Inset, Edge | `fit(width: int): int` |
| insetout | Inset | Edge | `inset(px: int): int` |
| edgeout | Edge | ROOT | `right(left: int, size: int): int` |
