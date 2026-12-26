# Station locker

Compute a locker charge after the free interval. Partial hours count. Apply the cap once.

Build a local Python library. Export the listed module functions. Each example starts fresh. Within a sequence keep state, record each refusal and continue. The arrow reports the last observation. Refusals leave state unchanged. Evaluate input checks in rule order before transitions. Exercise each ROOT expression through the exported functions. Return modules and executable tests.

## Rules

R01 • Refusal 1 • Meter. `metered(minutes)` minutes must be an integer from 0 through 1440 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R02 • Calculation 2 • Meter. `metered(minutes)` deducts the first 15 minutes and clamps the rest at zero.

R03 • Refusal 3 • Tariff. `charge(elapsed)` elapsed must be an integer from 0 through 1440 inclusive. Reject booleans and out-of-range or non-integer values with ValueError.

R04 • Part 4 • Tariff. `charge(elapsed)` uses 120 cents per started hour.

R05 • Calculation 5 • Tariff. `charge(elapsed)` caps one charge at 550 cents.

R06 • Join 6 • ROOT. `charge(metered(minutes))` computes a single visit charge in cents.

## Root acceptance

The complete call `charge(metered(minutes))` computes a single visit charge in cents.

Check the complete recipient separately, including every upstream conversion. A passing intermediate join alone is insufficient.

- `charge(metered(76)) -> 240`
- `charge(metered(75)) -> 120`
- `charge(metered(90)) -> 240`

## Rows

| Row | Operation | Kind | When | Declares | Positive | Adverse twin | Invariant twin | Witness | Unresolved | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| R01.1-Meter | `metered(minutes)` | Refusal | `type(minutes) is not int or minutes < 0 or minutes > 1440` | `ValueError` | `metered(1441) -> ValueError` | `metered(1440) -> 1425` | `metered(-1) -> ValueError` | sig | - | `metered(minutes)` minutes must be an integer from 0 through 1440 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R02.1-Meter | `metered(minutes)` | Calculation | - | `result = max(0, minutes - 15)` | `metered(15) -> 0` | `metered(16) -> 1` | `metered(10) -> 0` | val | - | `metered(minutes)` deducts the first 15 minutes and clamps the rest at zero. |
| R03.1-Tariff | `charge(elapsed)` | Refusal | `type(elapsed) is not int or elapsed < 0 or elapsed > 1440` | `ValueError` | `charge(-1) -> ValueError` | `charge(0) -> 0` | `charge(False) -> ValueError` | sig | - | `charge(elapsed)` elapsed must be an integer from 0 through 1440 inclusive. Reject booleans and out-of-range or non-integer values with ValueError. |
| R04.1-Tariff | `charge(elapsed)` | Part | - | `raw = 120 * ceil(elapsed / 60)` | `charge(60) -> 120` | `charge(61) -> 240` | `charge(59) -> 120` | val | - | `charge(elapsed)` uses 120 cents per started hour. |
| R05.1-Tariff | `charge(elapsed)` | Calculation | - | `result = min(raw, 550)` | `charge(241) -> 550` | `charge(240) -> 480` | `charge(900) -> 550` | val | - | `charge(elapsed)` caps one charge at 550 cents. |
| R06.1-ROOT | - | Join | - | `charge(metered(minutes))` | `charge(metered(76)) -> 240` | `charge(metered(75)) -> 120` | `charge(metered(90)) -> 240` | val | - | `charge(metered(minutes))` computes a single visit charge in cents. |

## Epochs

| Epoch | Module | Contract |
|---|---|---|
| Meter | meter.py | none ~ remove free minutes ~ R01 to R02 |
| Tariff | tariff.py | Meter ~ apply hourly rate and daily ceiling ~ R03 to R05 |

## Ports

| Port | Producer | Consumer | Operations |
|---|---|---|---|
| meterout | Meter | Tariff | `metered(minutes: int): int` |
| tariffout | Tariff | ROOT | `charge(elapsed: int): int` |
