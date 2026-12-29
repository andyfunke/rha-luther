# Dispatch board

Build a live parcel desk projection. A dispatch consumes boxes from one depot. The panel shows remaining pallet positions in pixels. Restocking changes the next reading. Keep carton counting, stock, scale and drawing separately observable.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Cartons. `cartons(units)` units must be an integer from 0 through 120 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Cartons. `cartons(units)` packs up to ten loose units together.

R03 • Refusal 3 • Order. `boxes(packed, loose)` packed must be an integer from 0 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R04 • Refusal 4 • Order. `boxes(packed, loose)` loose must be an integer from 0 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R05 • Calculation 5 • Order. `boxes(packed, loose)` adds sealed cartons to cartons newly packed.

R06 • Kept thing 6 • Depot. `balance = 24` begins with 24 cartons.

R07 • Refusal 7 • Depot. `send(count)` count must be an integer from 0 through 24 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R08 • Refusal 8 • Depot. `send(count)` raises PermissionError if stock is insufficient. Check input validity first.

R09 • Transition 9 • Depot. `send(count)` deducts exactly the combined count.

R10 • Calculation 10 • Depot. `send(count)` returns the stock left after dispatch. Zero is a read-only refresh.

R11 • Refusal 11 • Depot. `receive(count)` count must be an integer from 1 through 24 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R12 • Refusal 12 • Depot. `receive(count)` raises OverflowError when capacity would be exceeded. Check input validity first.

R13 • Transition 13 • Depot. `receive(count)` adds received cartons once.

R14 • Calculation 14 • Depot. `receive(count)` returns the restocked balance.

R15 • Calculation 15 • Depot. `remaining()` observes stock without changing it.

R16 • Order 16 • Depot. `send, receive` must run in request order. A refused call leaves the prior state intact.

R17 • Refusal 17 • Pallet. `places(left)` left must be an integer from 0 through 24 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R18 • Calculation 18 • Pallet. `places(left)` uses one position per started group of four cartons.

R19 • Refusal 19 • Zoom. `pitch(mode)` mode must be an integer from 0 through 1 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R20 • Calculation 20 • Zoom. `pitch(mode)` sets ten pixels per position in compact mode zero and twenty in mode one.

R21 • Refusal 21 • Panel. `pixels(slots, step)` slots must be an integer from 0 through 6 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R22 • Refusal 22 • Panel. `pixels(slots, step)` step must be an integer from 10 through 20 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R23 • Calculation 23 • Panel. `pixels(slots, step)` returns occupied bar width in pixels.

R24 • Join 24 • ROOT. `places(send(count))` is a required intermediate handoff in the complete ROOT expression below.

## Root acceptance

The complete call `pixels(places(send(boxes(packed, cartons(units)))), pitch(mode))` publishes the post-dispatch bar at the selected scale. Pass a valid mode. Refresh using zero packed and zero loose units.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `pixels(places(send(boxes(2, cartons(11)))), pitch(1)) -> 100`
- `pixels(places(send(boxes(2, cartons(11)))), pitch(0)) -> 50`
- `pixels(places(send(boxes(3, cartons(10)))), pitch(1)) -> 100`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Cartons | `cartons(units)` | Refusal | `type(units) is not int or units < 0 or units > 120` | `ValueError` | `cartons(-1) -> ValueError` | `cartons(0) -> 0` | `cartons(121) -> ValueError` | sig | - | `cartons(units)` units must be an integer from 0 through 120 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Cartons | `cartons(units)` | Calculation | - | `result = ceil(units / 10)` | `cartons(11) -> 2` | `cartons(10) -> 1` | `cartons(20) -> 2` | val | - | `cartons(units)` packs up to ten loose units together. |
| R03.1-Order | `boxes(packed, loose)` | Refusal | `type(packed) is not int or packed < 0 or packed > 12` | `ValueError` | `boxes(-1, 1) -> ValueError` | `boxes(0, 1) -> 1` | `boxes(13, 1) -> ValueError` | sig | - | `boxes(packed, loose)` packed must be an integer from 0 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R04.1-Order | `boxes(packed, loose)` | Refusal | `type(loose) is not int or loose < 0 or loose > 12` | `ValueError` | `boxes(1, -1) -> ValueError` | `boxes(1, 0) -> 1` | `boxes(1, 13) -> ValueError` | sig | - | `boxes(packed, loose)` loose must be an integer from 0 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R05.1-Order | `boxes(packed, loose)` | Calculation | - | `result = packed + loose` | `boxes(2, 3) -> 5` | `boxes(2, 2) -> 4` | `boxes(3, 2) -> 5` | val | - | `boxes(packed, loose)` adds sealed cartons to cartons newly packed. |
| R06.1-Depot | - | Kept thing | - | `balance = 24` | `remaining() -> 24` | `send(2); remaining() -> 22` | `send(0); remaining() -> 24` | val | - | `balance = 24` begins with 24 cartons. |
| R07.1-Depot | `send(count)` | Refusal | `type(count) is not int or count < 0 or count > 24` | `ValueError` | `send(-1) -> ValueError` | `send(0) -> 24` | `send(25) -> ValueError` | sig | - | `send(count)` count must be an integer from 0 through 24 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R08.1-Depot | `send(count)` | Refusal | `otherwise, count > balance` | `PermissionError` | `send(20); send(5) -> PermissionError` | `send(20); send(4) -> 0` | `send(24); send(1) -> PermissionError` | sig | - | `send(count)` raises PermissionError if stock is insufficient. Check input validity first. |
| R09.1-Depot | `send(count)` | Transition | - | `balance = balance - count` | `send(5); remaining() -> 19` | `send(6); remaining() -> 18` | `send(3); send(2); remaining() -> 19` | state | - | `send(count)` deducts exactly the combined count. |
| R10.1-Depot | `send(count)` | Calculation | - | `result = balance` | `send(3) -> 21` | `send(2) -> 22` | `send(3); send(0) -> 21` | val | - | `send(count)` returns the stock left after dispatch. Zero is a read-only refresh. |
| R11.1-Depot | `receive(count)` | Refusal | `type(count) is not int or count < 1 or count > 24` | `ValueError` | `receive(0) -> ValueError` | `send(1); receive(1) -> 24` | `receive(25) -> ValueError` | sig | - | `receive(count)` count must be an integer from 1 through 24 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R12.1-Depot | `receive(count)` | Refusal | `otherwise, balance + count > 24` | `OverflowError` | `receive(1) -> OverflowError` | `send(1); receive(1) -> 24` | `send(1); receive(2) -> OverflowError` | sig | - | `receive(count)` raises OverflowError when capacity would be exceeded. Check input validity first. |
| R13.1-Depot | `receive(count)` | Transition | - | `balance = balance + count` | `send(6); receive(3); remaining() -> 21` | `send(6); receive(2); remaining() -> 20` | `send(5); receive(2); remaining() -> 21` | state | - | `receive(count)` adds received cartons once. |
| R14.1-Depot | `receive(count)` | Calculation | - | `result = balance` | `send(5); receive(1) -> 20` | `send(5); receive(2) -> 21` | `send(6); receive(2) -> 20` | state | - | `receive(count)` returns the restocked balance. |
| R15.1-Depot | `remaining()` | Calculation | - | `result = balance` | `remaining() -> 24` | `send(1); remaining() -> 23` | `send(2); receive(2); remaining() -> 24` | val | - | `remaining()` observes stock without changing it. |
| R16.1-Depot | - | Order | - | `send, receive` | `send(6); receive(2); remaining() -> 20` | `receive(2); send(6); remaining() -> 18` | `send(7); receive(3); remaining() -> 20` | state | - | `send, receive` must run in request order. A refused call leaves the prior state intact. |
| R17.1-Pallet | `places(left)` | Refusal | `type(left) is not int or left < 0 or left > 24` | `ValueError` | `places(25) -> ValueError` | `places(24) -> 6` | `places(-1) -> ValueError` | sig | - | `places(left)` left must be an integer from 0 through 24 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R18.1-Pallet | `places(left)` | Calculation | - | `result = ceil(left / 4)` | `places(5) -> 2` | `places(4) -> 1` | `places(8) -> 2` | val | - | `places(left)` uses one position per started group of four cartons. |
| R19.1-Zoom | `pitch(mode)` | Refusal | `type(mode) is not int or mode < 0 or mode > 1` | `ValueError` | `pitch(2) -> ValueError` | `pitch(1) -> 20` | `pitch(-1) -> ValueError` | sig | - | `pitch(mode)` mode must be an integer from 0 through 1 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R20.1-Zoom | `pitch(mode)` | Calculation | - | `result = 10 + mode * 10` | `pitch(1) -> 20` | `pitch(0) -> 10` | `pitch(0); pitch(1) -> 20` | val | - | `pitch(mode)` sets ten pixels per position in compact mode zero and twenty in mode one. |
| R21.1-Panel | `pixels(slots, step)` | Refusal | `type(slots) is not int or slots < 0 or slots > 6` | `ValueError` | `pixels(7, 10) -> ValueError` | `pixels(6, 10) -> 60` | `pixels(-1, 10) -> ValueError` | sig | - | `pixels(slots, step)` slots must be an integer from 0 through 6 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R22.1-Panel | `pixels(slots, step)` | Refusal | `type(step) is not int or step < 10 or step > 20` | `ValueError` | `pixels(1, 21) -> ValueError` | `pixels(1, 20) -> 20` | `pixels(1, 9) -> ValueError` | sig | - | `pixels(slots, step)` step must be an integer from 10 through 20 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R23.1-Panel | `pixels(slots, step)` | Calculation | - | `result = slots * step` | `pixels(3, 20) -> 60` | `pixels(3, 10) -> 30` | `pixels(6, 10) -> 60` | val | - | `pixels(slots, step)` returns occupied bar width in pixels. |
| R24.1-ROOT | - | Join | - | `places(send(count))` | `places(send(4)) -> 5` | `places(send(3)) -> 6` | `places(send(5)) -> 5` | val | - | `places(send(count))` is a required intermediate handoff in the complete ROOT expression below. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Cartons | cartons.py | none ~ convert loose units ~ R01 to R02 |
| Order | order.py | Cartons ~ combine prepacked and loose cartons ~ R03 to R05 |
| Depot | depot.py | Order ~ track dispatch and replenishment ~ R06 to R16 |
| Pallet | pallet.py | Depot ~ derive occupied positions ~ R17 to R18 |
| Zoom | zoom.py | none ~ set display scale ~ R19 to R20 |
| Panel | panel.py | Pallet, Zoom ~ render the bar width ~ R21 to R23 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| cartonsout | Cartons | Order | `cartons(units: int): int` |
| orderout | Order | Depot | `boxes(packed: int, loose: int): int` |
| depotout | Depot | Pallet | `send(count: int): int; receive(count: int): int; remaining(): int` |
| palletout | Pallet | Panel | `places(left: int): int` |
| zoomout | Zoom | Panel | `pitch(mode: int): int` |
| panelout | Panel | ROOT | `pixels(slots: int, step: int): int` |
