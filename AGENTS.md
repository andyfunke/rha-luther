# Luther publication

Every patch must run `python -B tools/export.py` from the repository root. Include the regenerated `master.html` in the same commit whenever it changes. Never edit that page by hand. The GitHub workflow validates pull requests and regenerates on every push to main. It commits only a missing master refresh and requests a Pages rebuild.

For the selected definition edition use tools/edition/core.json and the two Patron guides. The following ordering applies only to the archived edition. Keep Charter steps in `agent/index.json`, core articles in the numbered sections of `index.html`, the open research agenda in reference/research.html, and guides and reading sequences in the order specified by `tools/master.py`. Add each new reading page once. Keep the original export in Git history and preserve source keys, body hashes and topic revisions. A live reading edition is a composition, not the archived byte stream. Resolve any missing page, duplicate anchor or key mismatch before publication.

Keep all reading text in the initial HTML response. Preserve a direct master link in the homepage, its copy prompt, README and llms.txt. Point each host's prompt at its own edition. Verify the first, middle and final definitions and end marker in the served response without JavaScript.

GitHub updates this repository and its Pages edition only. When publishing the mirrors, compare the rendered _site/master.html with each destination. Preserve host-specific links including the Static.app Jacquard CSV. Update rha.software through the rha-website web/dist checkout and RHA-Luther on Static.app by direct file upload. Verify each live response separately.
