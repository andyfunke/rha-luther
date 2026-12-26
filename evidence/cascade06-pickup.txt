# Pickup desk

Convert requested cartons to pieces, reserve from the same shelf across orders, and allow cancellations up to its original capacity.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Pack. `pieces(cartons)` cartons must be an integer from 1 through 8 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Pack. `pieces(cartons)` returns six pieces per carton.

R03 • Kept thing 3 • Shelf. `stock = 48` starts with 48 pieces on a fresh shelf.

R04 • Refusal 4 • Shelf. `reserve(qty)` qty must be an integer from 1 through 48 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R05 • Refusal 5 • Shelf. `reserve(qty)` raises PermissionError when too few remain. Check input validity first.

R06 • Transition 6 • Shelf. `reserve(qty)` removes requested pieces once.

R07 • Calculation 7 • Shelf. `reserve(qty)` returns remaining stock.

R08 • Refusal 8 • Shelf. `release(qty)` qty must be an integer from 1 through 48 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R09 • Refusal 9 • Shelf. `release(qty)` raises OverflowError if the return exceeds capacity. Check input validity first.

R10 • Transition 10 • Shelf. `release(qty)` restores pieces once.

R11 • Calculation 11 • Shelf. `release(qty)` returns restored stock.

R12 • Calculation 12 • Shelf. `available()` observes stock without changing it.

R13 • Order 13 • Shelf. `reserve, release` must run in request order. A refused call leaves the prior state intact.

R14 • Join 14 • ROOT. `reserve(pieces(cartons))` reserves complete cartons against current stock.

## Root acceptance

The complete call `reserve(pieces(cartons))` reserves complete cartons against current stock.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `reserve(pieces(3)) -> 30`
- `reserve(pieces(2)) -> 36`
- `reserve(pieces(1)); reserve(pieces(2)) -> 30`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Pack | `pieces(cartons)` | Refusal | `type(cartons) is not int or cartons < 1 or cartons > 8` | `ValueError` | `pieces(0) -> ValueError` | `pieces(1) -> 6` | `pieces(9) -> ValueError` | sig | - | `pieces(cartons)` cartons must be an integer from 1 through 8 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Pack | `pieces(cartons)` | Calculation | - | `result = cartons * 6` | `pieces(2) -> 12` | `pieces(1) -> 6` | `pieces(1); pieces(2) -> 12` | val | - | `pieces(cartons)` returns six pieces per carton. |
| R03.1-Shelf | - | Kept thing | - | `stock = 48` | `available() -> 48` | `reserve(1); available() -> 47` | `available(); available() -> 48` | val | - | `stock = 48` starts with 48 pieces on a fresh shelf. |
| R04.1-Shelf | `reserve(qty)` | Refusal | `type(qty) is not int or qty < 1 or qty > 48` | `ValueError` | `reserve(0) -> ValueError` | `reserve(1) -> 47` | `reserve(49) -> ValueError` | sig | - | `reserve(qty)` qty must be an integer from 1 through 48 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R05.1-Shelf | `reserve(qty)` | Refusal | `otherwise, qty > stock` | `PermissionError` | `reserve(42); reserve(7) -> PermissionError` | `reserve(42); reserve(6) -> 0` | `reserve(48); reserve(1) -> PermissionError` | sig | - | `reserve(qty)` raises PermissionError when too few remain. Check input validity first. |
| R06.1-Shelf | `reserve(qty)` | Transition | - | `stock = stock - qty` | `reserve(12); available() -> 36` | `reserve(11); available() -> 37` | `reserve(6); reserve(6); available() -> 36` | state | - | `reserve(qty)` removes requested pieces once. |
| R07.1-Shelf | `reserve(qty)` | Calculation | - | `result = stock` | `reserve(5) -> 43` | `reserve(4) -> 44` | `reserve(1); reserve(4) -> 43` | val | - | `reserve(qty)` returns remaining stock. |
| R08.1-Shelf | `release(qty)` | Refusal | `type(qty) is not int or qty < 1 or qty > 48` | `ValueError` | `release(0) -> ValueError` | `reserve(1); release(1) -> 48` | `release(49) -> ValueError` | sig | - | `release(qty)` qty must be an integer from 1 through 48 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R09.1-Shelf | `release(qty)` | Refusal | `otherwise, stock + qty > 48` | `OverflowError` | `release(1) -> OverflowError` | `reserve(1); release(1) -> 48` | `reserve(1); release(2) -> OverflowError` | sig | - | `release(qty)` raises OverflowError if the return exceeds capacity. Check input validity first. |
| R10.1-Shelf | `release(qty)` | Transition | - | `stock = stock + qty` | `reserve(5); release(3); available() -> 46` | `reserve(5); release(2); available() -> 45` | `reserve(3); release(1); available() -> 46` | state | - | `release(qty)` restores pieces once. |
| R11.1-Shelf | `release(qty)` | Calculation | - | `result = stock` | `reserve(5); release(4) -> 47` | `reserve(5); release(3) -> 46` | `reserve(2); release(1) -> 47` | state | - | `release(qty)` returns restored stock. |
| R12.1-Shelf | `available()` | Calculation | - | `result = stock` | `available() -> 48` | `reserve(2); available() -> 46` | `reserve(2); release(2); available() -> 48` | val | - | `available()` observes stock without changing it. |
| R13.1-Shelf | - | Order | - | `reserve, release` | `reserve(4); release(2); available() -> 46` | `release(2); reserve(4); available() -> 44` | `reserve(6); release(4); available() -> 46` | state | - | `reserve, release` must run in request order. A refused call leaves the prior state intact. |
| R14.1-ROOT | - | Join | - | `reserve(pieces(cartons))` | `reserve(pieces(3)) -> 30` | `reserve(pieces(2)) -> 36` | `reserve(pieces(1)); reserve(pieces(2)) -> 30` | val | - | `reserve(pieces(cartons))` reserves complete cartons against current stock. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Pack | pack.py | none ~ convert cartons to pieces ~ R01 to R02 |
| Shelf | shelf.py | Pack ~ hold stock between requests ~ R03 to R13 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| packout | Pack | Shelf | `pieces(cartons: int): int` |
| shelfout | Shelf | ROOT | `reserve(qty: int): int; release(qty: int): int; available(): int` |
