# Ticket window

Seat a party using a shared remaining inventory, quote in cents and undo the latest sale once. A declined sale must not replace the last accepted sale.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Party. `party(adults, minors)` adults must be an integer from 1 through 6 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Refusal 2 • Party. `party(adults, minors)` minors must be an integer from 0 through 6 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R03 • Calculation 3 • Party. `party(adults, minors)` counts each attendee once.

R04 • Kept thing 4 • Window. `free = 12` begins with twelve seats.

R05 • Kept thing 5 • Window. `last = 0` begins with no reversible sale.

R06 • Refusal 6 • Window. `sell(size)` size must be an integer from 1 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R07 • Refusal 7 • Window. `sell(size)` raises PermissionError when the party will not fit. Check input validity first.

R08 • Transition 8 • Window. `sell(size)` deducts seats and remembers just this party.

R09 • Calculation 9 • Window. `sell(size)` returns the number sold, never the remaining inventory.

R10 • Refusal 10 • Window. `undo()` raises LookupError without a reversible sale.

R11 • Transition 11 • Window. `undo()` restores only the latest sale and clears undo history.

R12 • Calculation 12 • Window. `undo()` returns free seats after restoration.

R13 • Calculation 13 • Window. `seats()` observes the seats without consuming the undo.

R14 • Order 14 • Window. `sell, undo` must run in request order. A refused call leaves the prior state intact.

R15 • Refusal 15 • Boxoffice. `price(sold)` sold must be an integer from 1 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R16 • Calculation 16 • Boxoffice. `price(sold)` charges 800 cents for each seat sold.

R17 • Join 17 • ROOT. `sell(party(adults, minors))` is a required intermediate handoff in the complete ROOT expression below.

## Root acceptance

The complete call `price(sell(party(adults, minors)))` returns cents for the seats sold in this transaction.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `price(sell(party(2, 1))) -> 2400`
- `price(sell(party(1, 1))) -> 1600`
- `price(sell(party(1, 2))) -> 2400`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Party | `party(adults, minors)` | Refusal | `type(adults) is not int or adults < 1 or adults > 6` | `ValueError` | `party(0, 1) -> ValueError` | `party(1, 1) -> 2` | `party(7, 0) -> ValueError` | sig | - | `party(adults, minors)` adults must be an integer from 1 through 6 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Party | `party(adults, minors)` | Refusal | `type(minors) is not int or minors < 0 or minors > 6` | `ValueError` | `party(1, -1) -> ValueError` | `party(1, 0) -> 1` | `party(1, 7) -> ValueError` | sig | - | `party(adults, minors)` minors must be an integer from 0 through 6 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R03.1-Party | `party(adults, minors)` | Calculation | - | `result = adults + minors` | `party(2, 3) -> 5` | `party(2, 4) -> 6` | `party(3, 2) -> 5` | val | - | `party(adults, minors)` counts each attendee once. |
| R04.1-Window | - | Kept thing | - | `free = 12` | `seats() -> 12` | `sell(2); seats() -> 10` | `seats(); seats() -> 12` | val | - | `free = 12` begins with twelve seats. |
| R05.1-Window | - | Kept thing | - | `last = 0` | `undo() -> LookupError` | `sell(1); undo() -> 12` | `seats(); undo() -> LookupError` | sig | - | `last = 0` begins with no reversible sale. |
| R06.1-Window | `sell(size)` | Refusal | `type(size) is not int or size < 1 or size > 12` | `ValueError` | `sell(0) -> ValueError` | `sell(1) -> 1` | `sell(13) -> ValueError` | sig | - | `sell(size)` size must be an integer from 1 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R07.1-Window | `sell(size)` | Refusal | `otherwise, size > free` | `PermissionError` | `sell(10); sell(3) -> PermissionError` | `sell(10); sell(2) -> 2` | `sell(12); sell(1) -> PermissionError` | sig | - | `sell(size)` raises PermissionError when the party will not fit. Check input validity first. |
| R08.1-Window | `sell(size)` | Transition | - | `free = free - size; last = size` | `sell(5); seats() -> 7` | `sell(6); seats() -> 6` | `sell(2); sell(3); seats() -> 7` | state | - | `sell(size)` deducts seats and remembers just this party. |
| R09.1-Window | `sell(size)` | Calculation | - | `result = size` | `sell(5) -> 5` | `sell(4) -> 4` | `sell(2); sell(5) -> 5` | val | - | `sell(size)` returns the number sold, never the remaining inventory. |
| R10.1-Window | `undo()` | Refusal | `last == 0` | `LookupError` | `sell(1); undo(); undo() -> LookupError` | `sell(1); undo() -> 12` | `undo() -> LookupError` | sig | - | `undo()` raises LookupError without a reversible sale. |
| R11.1-Window | `undo()` | Transition | - | `free = free + last; last = 0` | `sell(2); sell(3); undo(); seats() -> 10` | `sell(1); sell(3); undo(); seats() -> 11` | `sell(2); sell(4); undo(); seats() -> 10` | state | - | `undo()` restores only the latest sale and clears undo history. |
| R12.1-Window | `undo()` | Calculation | - | `result = free` | `sell(2); undo() -> 12` | `sell(1); sell(2); undo() -> 11` | `sell(4); undo() -> 12` | state | - | `undo()` returns free seats after restoration. |
| R13.1-Window | `seats()` | Calculation | - | `result = free` | `sell(4); seats() -> 8` | `sell(3); seats() -> 9` | `sell(4); seats(); seats() -> 8` | state | - | `seats()` observes the seats without consuming the undo. |
| R14.1-Window | - | Order | - | `sell, undo` | `sell(3); undo(); seats() -> 12` | `undo(); sell(3); seats() -> 9` | `sell(4); undo(); seats() -> 12` | state | - | `sell, undo` must run in request order. A refused call leaves the prior state intact. |
| R15.1-Boxoffice | `price(sold)` | Refusal | `type(sold) is not int or sold < 1 or sold > 12` | `ValueError` | `price(0) -> ValueError` | `price(1) -> 800` | `price(13) -> ValueError` | sig | - | `price(sold)` sold must be an integer from 1 through 12 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R16.1-Boxoffice | `price(sold)` | Calculation | - | `result = sold * 800` | `price(2) -> 1600` | `price(1) -> 800` | `price(1); price(2) -> 1600` | val | - | `price(sold)` charges 800 cents for each seat sold. |
| R17.1-ROOT | - | Join | - | `sell(party(adults, minors))` | `sell(party(2, 1)) -> 3` | `sell(party(1, 1)) -> 2` | `sell(party(1, 2)) -> 3` | val | - | `sell(party(adults, minors))` is a required intermediate handoff in the complete ROOT expression below. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Party | party.py | none ~ validate group size ~ R01 to R03 |
| Window | window.py | Party ~ sell and undo seats ~ R04 to R14 |
| Boxoffice | boxoffice.py | Window ~ charge per sale ~ R15 to R16 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| partyout | Party | Window | `party(adults: int, minors: int): int` |
| windowout | Window | Boxoffice | `sell(size: int): int; undo(): int; seats(): int` |
| boxofficeout | Boxoffice | ROOT | `price(sold: int): int` |
