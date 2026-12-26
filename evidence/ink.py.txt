"""inkout of Ink. Written by codegen from the rows: do not edit."""


def ink(units):
    if type(units) not in (int,):
        raise ValueError
    if units < 0:
        raise ValueError
    if units > 250:
        raise ValueError
    return units * 7
