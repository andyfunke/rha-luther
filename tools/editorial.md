# Definition runner

Run from a clean Luther checkout after `python -B tools/export.py`.

    python -B tools/editorial.py /path/to/janus/core.py /private/wiki-review
    python -B tools/check_editorial.py /path/to/janus/core.py

The runner expects the Codex skills in CODEX_HOME/skills (default ~/.codex/skills)
and the [Janus reference](https://github.com/andyfunke/janus/blob/bfa81085d629be4b2a07f2fa4f06e42e2de3cef2/janus/core.py).
It checks the reference digest before loading. The browser build never reads
the private directory. Keep it outside all public checkouts.

## Serving the queue

The invoking intelligence is the reader and writer. The CLI performs the
comparison, schedules each next operation and checks the structure of returns.
It does not authenticate chat authors, judge truth from a digest, call a model,
or publish candidates. Treat answers as trusted, reviewed host inputs. Never
load unreviewed generation as a verified observation.

1. Open the printed snapshot. Each topic has a subject, status, pending
   requests and receipts. Check each request's protocol revisions against
   the local skills before acting. Record the reply as a value in the private
   answers.json object keyed by that request's ticket. Rerun the same command.
   Retain previous answers and snapshots for replay. Python hosts can instead
   call editorial.run(path, answers) to return a dictionary directly.
2. For janus.frame follow the installed Janus CONTRACT.md. Recover actual
   chat passages and opposing evidence. Supply a packet with sources (an
   object from origin ID to locator and literal span) and frame (the native
   Janus request). Bind case to the full subject pin. Use one world for
   settled duties. Otherwise give distinct material alternatives, predictions
   and the exact work each requires. Represent compatible combinations too.
   Keep scope open for uncovered alternatives. Each step is one indivisible
   editorial obligation. Give it an explicit order and use the same ID only
   for identical duties. List steps in the intended reading order.
   Check observations, then call editorial.seal(packet) to assign the cut.
   Never reseal stale evidence to pass it off as current.
3. Serve every exposed node independently. Its context includes previous
   returns and the same frozen source packet. Follow the named skill for
   each phase. Each required field holds a substantive account, except for
   the structured fields below. Recompose preserves dissent before sieving.
   Enumeration records the draft and reader tests. Reduction affects only
   the draft. An unchanged draft needs a search exhaustion account. Megistus
   lowers to a sentences object keyed by every needed step and independently
   checks the result upward. Mark self-review as such.
4. For enumeration and reduction return operations keyed by the requested
   operations. Each has either an exclude reason or a sequence of records
   with name and result in the specified invariant order. Apply the tiers
   in the order specified by the skill. On gated requests submit judgments
   for each step and @join. Each maps the six named gates to state, reason,
   and sources (origin IDs). Include residuals as a list. Missing observations
   remain missing. A failed node is held for correction. A branch failure
   does not refute its premise.
5. Retain the full Janus disposition. An open partition, contradictory
   observations, excluded receipts, no survivors or no shared work cannot
   merge. Inspect probe for the next distinguishing check. Return a failed
   comparison to the caller, record a new observation only on evidence, and
   reissue the frame on a fresh cut. The runner replays comparison from the
   original worlds on each invocation, including after withdrawals. A changed
   cut invalidates prior node replies. Unchanged subjects reuse their replies.
6. Only identical prose for shared steps enters joint.converge. Examine the
   composed text against the original tests, its affected readers, siblings
   and an unchanged control. Reissue affected frames on changed dependencies.
   UNVERIFIED is a private candidate for editorial review. It never changes the
   published source. OPEN and HOLD are unfinished. Run the ordinary publication
   workflow separately for approved content.

The test harness uses synthetic evidence and judgments. It exercises orchestration
and rejection paths only. It is never imported by the runner.

## Restart after the withdrawn edition

The four illustration commits ending at 366be7e have no admissible review
receipts. Keep their inputs and generated answers out of new workspaces.
The inventory separates pinned definitions, supplementary invariant entries
and guides. Adding a subject requires its own scope decision.

1. Record the original passage, the question it leaves unanswered and the
   exact owner messages, including corrections and counterevidence. Distinguish
   an owner statement from quoted model output. Hold missing evidence.
2. Before drafting, freeze a reader task, expected answer, plausible wrong
   answer and unchanged control. Preserve that version separately. Explain why
   each alternative matters. Count a single world as a direct duty, never as
   a comparison between rivals.
3. Keep the actual first draft. Preserve failed attempts and unresolved
   alternatives. If no shorter equivalent is found, report no reduction.
   Retain the actual lowered text and test it in the assembled page.
4. Give a separate reviewer the evidence and reader task without the author's
   verdict. Record what the reviewer recovered, what failed when the decisive
   premise was withdrawn, and what stayed invariant. Judge each Hecate gate
   for the claim and join from those observations. Leave missing reviews open.
5. Separate source coverage, host returns, rival comparisons, reader results,
   editorial acceptance and live publication in every report. Never derive
   approval from a receipt count. Publish only individually accepted changes.
