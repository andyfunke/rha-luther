"""Fail on a relative link or anchor in a served root page that points at nothing."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
# A keyed page whose bytes are preserved. Its link is reported here instead of being repaired.
KNOWN = {'mechanical.html: article-mechanicalgen.html#calculation (no such anchor)'}


def main(root=ROOT):
    root = Path(root)
    pages = {p.name: p for p in root.glob('*.html')}
    ids = {n: set(re.findall(r'\bid="([^"]+)"', p.read_text('utf8', 'replace'))) for n, p in pages.items()}
    misses = []
    for name, path in sorted(pages.items()):
        text = path.read_text('utf8', 'replace')
        for href in re.findall(r'(?:href|src)="([^"]+)"', text):
            if re.match(r'(https?:|mailto:|javascript:|data:)', href) or "'" in href or '+' in href:
                continue
            u = urlparse(href)
            target = unquote(u.path) if u.path else name
            if not (root / target).exists():
                misses.append(f'{name}: {href}')
            elif u.fragment and target.endswith('.html') and not u.fragment.startswith('luther:') \
                    and target in ids and u.fragment not in ids[target]:
                misses.append(f'{name}: {href} (no such anchor)')
    misses = [m for m in misses if m not in KNOWN]
    for m in misses:
        print(m)
    print(f'links ok: {len(pages)} pages' if not misses else f'{len(misses)} broken links')
    return 1 if misses else 0


if __name__ == '__main__':
    sys.exit(main())
