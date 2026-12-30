"""Re-mint the Supergit keys for the wiki's home index, articles and Patron name notes.

Usage: python -B tools/mint_wiki_keys.py /path/to/supergit/skills/supergit/scripts/supergit/hashing.py
Run it after editing tools/edition/wiki.json or anything in tools/edition/docs. It runs the export,
which asks Supergit for each key and revision and rewrites tools/edition/wiki-keys.json.
"""
import os, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
h = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(os.environ.get('SUPERGIT_HASHING', ''))
assert h.is_file(), 'give the path to Supergit hashing.py'
subprocess.run([sys.executable, '-B', 'tools/export.py'], cwd=ROOT, check=True, env=dict(os.environ, SUPERGIT_HASHING=str(h), MINT_WIKI_KEYS='1'))
