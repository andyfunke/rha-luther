"""sheetsout of Sheets. Written by codegen from the rows: do not edit."""


def sheets(pages):
    if type(pages) not in (int,):
        raise ValueError
    if pages < 0:
        raise ValueError
    if pages > 500:
        raise ValueError
    return -(-pages // 2)
