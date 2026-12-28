# RHA Wiki

[Open the study guide](https://andyfunke.github.io/rha-luther/) · [Complete text for bots](https://andyfunke.github.io/rha-luther/master.html) · [Luther archive](https://andyfunke.github.io/rha-luther/archive.html)

The public edition includes the guide, 59 RHA articles and their glossary entries, 123 research proposals, sources and the historical compendium in one HTML response. Search the article index from any subject page. Each RHA subject has a stable entry page and links to related readings. The final marker is end-of-wiki.

Edit the current material under tools/edition and run python -B tools/export.py. Commit the generated root files with their sources. The exporter rebuilds the historical compendium against the original index and checks it byte for byte before rendering the new edition. Keep legacy article routes stable. The archive ZIP contains the complete previous site.

## Test modules

[Mudlark trial](https://andyfunke.github.io/rha-luther/mudlark.html) · [Atlas receipts](https://andyfunke.github.io/rha-luther/mudlark-atlas.html) · [491 exchange rows](https://andyfunke.github.io/rha-luther/mudlark-atlas.csv)

The ordinary exporter reads reviewed historical data under tools/mudlark. To reproduce the data import, run `python -B tools/import_mudlark.py PATH_TO_COMPONENTS_ZIP` with the original pinned trial archive. The importer validates the supplied records without executing the bundled software.

## Historical README

# Luther — The Interactive RHA Compendium

**[Read the complete compendium on one page](https://rha.software/master.html)** · [GitHub Pages edition](https://andyfunke.github.io/rha-luther/master.html) · [Generated HTML](master.html)

**[Read Luther](https://andyfunke.github.io/rha-luther/)** · [Use the Luther skill](https://github.com/andyfunke/luther-skill) · [Glossary](https://andyfunke.github.io/rha-luther/glossary.html) · [Worked example](https://andyfunke.github.io/rha-luther/mechanical.html)

Luther documents the Recursive Healing Algorithm (RHA), its Patrons, and the procedures that turn a specification into tests, software and evidence of what the software actually did.

The compendium and the [Luther agent skill](https://github.com/andyfunke/luther-skill) work together. **The skill applies RHA’s own Patrons to the task of understanding RHA.** If you already run RHA through your AI assistant, you can use that same conversation as a human-in-the-loop instruction manual. You supply the problem and decide what matters. Your assistant can explain the relevant operation, use your corrections and apply the result to your work.

## How to use Luther

- **Read independently.** Start with [MechanicalGen from specification to invoice](https://andyfunke.github.io/rha-luther/mechanical.html). Follow one request through specification, generation and billing. Use the [subject index](https://andyfunke.github.io/rha-luther/) or [alphabetical index](https://andyfunke.github.io/rha-luther/alphabetical.html) for individual terms.
- **Use your own AI.** Open [Use Luther with your own AI](https://andyfunke.github.io/rha-luther/#read-with-ai), copy the prompt and paste it into a chat with an assistant that can read web links. Add a question or an example from your work. A single conversation requires no installation.
- **Install for repeated use.** Give a compatible skill installer the [skills/luther folder](https://github.com/andyfunke/luther-skill/tree/main/skills/luther). In Codex, start a new session and type `$luther` followed by your question. The [skill repository](https://github.com/andyfunke/luther-skill#readme) includes offline instructions and the bundled reference material.
- **Try a commission.** Inspect the [ten Jacquard specimens](https://andyfunke.github.io/rha-luther/specimens.html) or download [three examples of increasing complexity](https://github.com/andyfunke/rha-jacquard-test-specs). Reading the compendium does not start a software build.

## Why use the skill?

Suppose you ask, “Both functions passed their tests. Why did we bill 21 cents for a three-page duplex order?”

At seven cents per page, 21 cents is correct. At seven cents per physical sheet, the price is 14 cents. Your assistant may first ask which unit the customer agreed to. When you reply, “The contract already says sheets,” the next useful question changes. What value did the billing function receive? A caller can pass three pages where it should have passed two sheets. A one-page order conceals that mistake.

That short exchange uses several Patron operations. Janus compares the readings, Archimedes identifies a distinguishing example, and Lovelace uses your correction to choose the next step. Megistus connects the explanation to what the customer received. The [skill instructions](https://github.com/andyfunke/luther-skill/blob/main/skills/luther/SKILL.md) describe how other Patrons contribute when the question calls for them.

You can pursue a side question, ask for a different example or stop once you can make the decision yourself. The [reading sequences](https://andyfunke.github.io/rha-luther/rails.html) are optional.

## Repository map

| Directory | Contents |
|---|---|
| [Articles](articles) | 192 canonical subjects, organized by subject family |
| [Foundations](articles/foundations) | RHA family and governing principles |
| [Patrons](articles/patrons) | Profiles, operations and exchanges |
| [Construction](articles/construction) | Specification, contracts, TestGen, CodeGen and ArtifactGen |
| [Constellation](articles/constellation) | Operation, recovery and ports by actor |
| [Verification](articles/verification) | Judgments, controls, experiments and evidence |
| [Research](articles/research) | Investigations, representations and proposals |
| [Applications](articles/applications) | Hypothetical commissions |
| [Luther](articles/luther) | Construction of the compendium and Quipu references |
| [Guides](guides) | Worked explanations, use cases, exercises and specimen catalog |
| [Reference](reference) | Glossary, indexes, operation register, sources and agent access |
| [Reading sequences](reading-sequences) | 16 ordered paths through the subjects |
| [Agent data](agent) | Canonical JSON records, rail packets, exercises and expected answers |
| [Evidence](evidence) | Jacquard inputs, bounded observations and example outputs |
| [Assets](assets) | Search, browser calculations and styling |

## Agent access

Start with [llms.txt](https://andyfunke.github.io/rha-luther/llms.txt), the [rail index](https://andyfunke.github.io/rha-luther/agent/index.json) or the [complete graph](https://andyfunke.github.io/rha-luther/agent/graph.json). Resolve relative links from their containing packet. Preserve each topic’s revision, source and status. A declared connection describes a possible exchange. Establishing execution requires evidence from a run.

## Publishing and local use

GitHub Pages uses the main branch. Each moved page has a permalink preserving its published address, including links already embedded in the skill. The JSON endpoints remain directly readable. To create a standalone copy with Python 3, run `python tools/export.py` and open `_site/index.html`. The export uses only the standard library.

## Updating the master page

Every patch runs `python -B tools/export.py` from this repository. Commit the regenerated `master.html` with its sources. The [update instructions](AGENTS.md) describe ordering, validation and mirror publication. GitHub Actions repeats the build on every push to main and commits a missing refresh.
