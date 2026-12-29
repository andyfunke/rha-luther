"""Host-driven editorial passes. Inputs and receipts stay outside the publication tree."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path(os.environ.get("CODEX_HOME", Path.home()/".codex"))/"skills"
JANUS_SHA = "d475e8f56a1973334a4593b01b7177a0109afd2291a6f15f9471895cf7a02795"
GATES = ("Necessity", "Sufficiency", "Discrimination", "Composition", "Reconstruction", "Closure")
INVARIANTS = ("Decomposition", "Enumeration", "Recursion", "Demarcation", "Convergence")
LAYERS = ("Research", "Logical inference", "Interpolation", "Evaluation", "Adjudication", "Synthesis")
REDUCTIONS = ("Elimination", "Consolidation", "Reconstruction")
PHASES = {
    "hecate.recompose": "Rebuild the node from the supplied spans. Preserve alternatives and qualifications without sieving.",
    "hecate.enumerate": "EXPAND through all three tiers. Trace each proposed distinction to evidence. State a reader test.",
    "hecate.reduce": "CONTRACT the additions only. Preserve supported distinctions and counterexamples. Minimize word count. Record exclusions and search exhaustion.",
    "megistus.lower": "Lower retained distinctions into exact wiki sentences keyed by step ID. Trace each back to its obligation.",
    "megistus.converge": "Challenge the exact lowering and its joins against the frozen tests. Return observations, not a vote.",
    "joint.converge": "Recheck the exact merged article, its readers, rejected alternatives and an unchanged control.",
}
FIELDS = {
    "hecate.recompose": ("text", "qualifications"),
    "hecate.enumerate": ("distinctions", "reader_test", "counterexample", "draft"),
    "hecate.reduce": ("reduced", "preservation", "dispositions", "exhaustion"),
    "megistus.lower": ("sentences", "reverse_trace"),
    "megistus.converge": ("observations", "reviewer"),
    "joint.converge": ("observations", "reviewer"),
}
CHARTER = "Add at least one evidenced explanatory sentence. Preserve original wording, scope, status, pins and counterexamples. Never publish private evidence."


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def load(name, path, digest=None):
    if digest:
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, "unexpected Janus revision")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sg = load("hashing", SKILLS/"supergit/scripts/supergit/hashing.py")


def census():
    records = sg.parse((ROOT/"agent/glossary.json").read_bytes())
    catalog = (ROOT/"catalog.js").read_text("utf8").split("=", 1)[1].strip().rstrip(";")
    terms = sg.parse(catalog.encode())
    for title, href, kind, definition in terms:
        if kind == "Invariant":
            slug = href.removeprefix("article-").removesuffix(".html")
            key = sg.mint("luther", "invariant", slug)["key"]
            records.append(dict(topic=slug, term=title, definition=definition,
                                pin=key+"@"+sg.revision([title, href, definition]), url=href))
    result = {r["topic"]: r for r in records}
    require(len(result) == len(records) == len([t for t in terms if t[2] != "Guide"])
            and {r["term"] for r in records} == {t[0] for t in terms if t[2] != "Guide"},
            "catalog and glossary disagree; regenerate and review")
    return result


def text(value):
    return isinstance(value, str) and bool(value.strip())


def check_result(phase, result, previous, steps, sources):
    require(isinstance(result,dict), "invalid host return")
    for field in FIELDS[phase]:
        require(result.get(field) and (field == "sentences" or text(result[field])), field)
    if phase in ("hecate.enumerate","hecate.reduce"):
        expected = LAYERS if phase == "hecate.enumerate" else REDUCTIONS
        require(set(result["operations"]) == set(expected), "missing operation accounting")
        active = False
        for operation in expected:
            row = result["operations"][operation]
            if "exclude" in row:
                require(text(row["exclude"]) and len(row)==1, "unjustified exclusion")
                continue
            active = True
            require([x["name"] for x in row["sequence"]] == list(INVARIANTS)
                    and all(text(x["result"]) for x in row["sequence"]), "invariant sequence")
        require(active, "no active operations")
    if phase == "megistus.lower":
        sentences = result["sentences"]
        require(isinstance(sentences, dict) and set(sentences) == set(steps)
                and all(text(s) for s in sentences.values()), "unmapped lowering")
    if phase == "hecate.reduce":
        draft = previous["hecate.enumerate"]["draft"]
        reduced = result["reduced"]
        require(not (draft.startswith("For the reader considering ") and
                     draft.endswith("the following detail matters. "+reduced)),
                "rejected prefabricated reduction")
        require(reduced == draft or len(reduced.split()) < len(draft.split()), "no strict improvement")
    if phase in ("hecate.enumerate", "hecate.reduce") or phase.endswith(".converge"):
        subjects = set(steps) | {"@join"}
        require(set(result["judgments"]) == subjects, "missing claim or join")
        for subject in subjects:
            gates = result["judgments"][subject]
            require(set(gates) == set(GATES), "incomplete judgments")
            for gate, verdict in gates.items():
                require(verdict["state"] == "PASS" and text(verdict["reason"])
                        and verdict["sources"] and set(verdict["sources"]) <= set(sources),
                        subject+" / "+gate)
        require(result["residuals"] == [], "open obligations")


def cut(packet):
    q = packet["frame"]
    return sg.revision(dict(sources=packet["sources"], frame={k:v for k,v in q.items()
            if k not in ("cut","observations")}, observations=[{k:v for k,v in x.items() if k!="cut"}
            for x in q["observations"]]))


def seal(packet):
    """For the trusted caller after checking the observations against their sources."""
    q = packet["frame"]
    q["cut"] = cut(packet)
    for observation in q["observations"]:
        observation["cut"] = q["cut"]
    return packet


def advance(janus, record, answers, protocols):
    pending, receipts = [], []
    state = dict(subject=record, pending=pending, receipts=receipts, status="OPEN")

    def ask(phase, context):
        request = dict(subject=record, phase=phase, charter=CHARTER, protocols=protocols,
                       instruction=PHASES.get(phase, "Frame the reader decision, sources, rival premises, predictions and frozen controls."),
                       required=FIELDS.get(phase, ("frame", "sources")), context=context)
        if phase in ("hecate.enumerate","hecate.reduce"):
            request.update(operations=LAYERS if phase=="hecate.enumerate" else REDUCTIONS,
                           invariants=INVARIANTS)
        if "operations" in request or phase.endswith(".converge"):
            request.update(gates=GATES, required=(*request["required"],"judgments","residuals"))
        ticket = sg.revision(request)
        if ticket not in answers:
            pending.append(dict(ticket=ticket, **request))
            return None
        answer = answers[ticket]
        receipts.append(dict(ticket=ticket, phase=phase, revision=sg.revision(answer)))
        return answer

    packet = ask("janus.frame", {})
    if packet is None:
        return state
    sources = packet["sources"]
    require(isinstance(sources, dict) and sources and all(text(k) and text(v["locator"])
            and text(v["span"]) for k,v in sources.items()), "missing chat evidence")
    q = packet["frame"]
    require(q["case"] == record["pin"], "wrong case")
    require(q["cut"] == cut(packet), "stale evidence cut")
    require(all(o["origin"] in sources for o in q["observations"]), "unbound observation")
    janus.frame(q)
    worlds = janus.fork(q)
    steps, checks = janus.project(q, worlds)
    require(len(worlds) == 1 or len({frozenset(w["needs"]) for w in worlds.values()}) > 1,
            "cosmetic fork: use one direct-duty node")
    require(all(s["receiver"] == q["receiver"] for s in steps.values()), "different recipient")
    require(set(steps) == {s for w in worlds.values() for s in w["needs"]}, "orphan step")
    require("@join" not in steps and all(w["needs"] for w in worlds.values()), "empty node")
    state["contest"] = {k:janus.contest(worlds,k) for k in checks}
    state["branches"] = branches = {}
    for key, world in worlds.items():
        history = branches[key] = {}
        for phase in list(PHASES)[:-1]:
            context = dict(packet=packet, node=key, premises=world, previous=history.copy())
            result = ask(phase, context)
            if result is None:
                break
            try:
                check_result(phase,result,history,world["needs"],sources)
            except (KeyError,TypeError,ValueError) as e:
                history["hold"] = dict(phase=phase, reason=str(e), counterexample=result)
                break
            history[phase] = result
    # Only qualified observations in the trusted frame decide survival.
    # Editorial failures never defeat a rival by themselves.
    decision = state["janus"] = janus.compare(q)
    if decision["probe"]:
        state["probe"] = decision["probe"]
    if pending:
        return state
    if decision["status"] != "bounded" or decision["excluded"] or not decision["common"]:
        state["status"] = "HOLD"
        state["next"] = {"conflict":"resolve conflicting receipts", "no-survivor":"return counterexamples to Hecate",
                         "gap":"complete coverage"}.get(decision["status"],"resolve exclusions or probe rivals")
        return state
    if any("hold" in branches[k] for k in decision["live"]):
        state["status"] = "HOLD"
        state["next"] = "repair failed node at its first failed phase"
        return state
    merged = {}
    for step in steps:
        if step not in decision["common"]:
            continue
        variants = {branches[k]["megistus.lower"]["sentences"][step] for k in decision["live"]}
        if len(variants) != 1:
            state.update(status="HOLD", next="reconcile different lowerings for "+step)
            return state
        merged[step] = variants.pop()
    require(len(set(merged.values())) == len(merged) and
            all(s not in record["definition"] for s in merged.values()), "duplicate prose")
    composed = record["definition"]+" "+" ".join(merged.values())
    joint = ask("joint.converge", dict(packet=packet, branches=branches, decision=decision,
                                      additions=merged, composed=composed))
    if joint is not None:
        state["joint"] = joint
        try:
            check_result("joint.converge",joint,{},merged,sources)
        except (KeyError,TypeError,ValueError) as err:
            state.update(status="HOLD", reason=str(err))
        else:
            state.update(status="UNVERIFIED", candidate=merged, composed=composed)
    return state


def run(janus_path, answers):
    janus = load("janus_core", janus_path, JANUS_SHA)
    docs = ["supergit/references/doctrine.md", "janus/SKILL.md", "janus/CONTRACT.md",
            "triple-hecate/SKILL.md", "triple-hecate/references/triple_hecate.md",
            "trismegistus/SKILL.md", "trismegistus/references/trismegistus.md"]
    protocols = {doc:hashlib.sha256((SKILLS/doc).read_bytes()).hexdigest() for doc in docs}
    protocols.update(janus=JANUS_SHA, runner=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    result = {}
    for key, record in census().items():
        try:
            result[key] = advance(janus, record, answers, protocols)
        except (KeyError, TypeError, ValueError, AttributeError, IndexError) as err:
            result[key] = dict(subject=record, status="HOLD", reason=str(err), pending=[])
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("janus", type=Path, help="Path to the Janus reference janus/core.py")
    cli.add_argument("workspace", type=Path, help="Private directory outside the wiki repository")
    args = cli.parse_args()
    work = args.workspace.resolve()
    require(not work.is_relative_to(ROOT), "private evidence belongs outside the repository")
    work.mkdir(parents=True, exist_ok=True)
    answer_file = work/"answers.json"
    replies = sg.parse(answer_file.read_bytes()) if answer_file.exists() else {}
    require(isinstance(replies, dict), "answers must be keyed by request digest")
    states = run(args.janus, replies)
    used = {r["ticket"] for s in states.values() for r in s["receipts"]}
    require(not (set(replies) - used), "unused or stale answers; isolate prior runs before replay")
    digest = sg.revision(states)
    snapshot = work/(digest+".json")
    if not snapshot.exists():
        snapshot.write_text(json.dumps(states, ensure_ascii=False, indent=2), encoding="utf8")
    require(sg.revision(sg.parse(snapshot.read_bytes())) == digest, "snapshot changed")
    print(snapshot)
    from collections import Counter
    print(Counter(x["status"] for x in states.values()))
    print(Counter(p["phase"] for x in states.values() for p in x["pending"]))
    print("Host returns by phase (content and provenance unverified):",
          Counter(r["phase"] for s in states.values() for r in s["receipts"]))
    print("Janus frames by world count:", Counter(len(s["branches"]) for s in states.values()
                                                   if "branches" in s))
    print("This runner cannot grant editorial approval.")
