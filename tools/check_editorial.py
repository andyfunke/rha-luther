"""Protocol fixtures only. These are not editorial judgments."""
import copy
import os
import sys
import unittest
from pathlib import Path

_hashing = Path(os.environ.get("CODEX_HOME", Path.home()/".codex"))/"skills/supergit/scripts/supergit/hashing.py"
if not _hashing.exists():
    print("editorial protocol skipped: supergit not found at " + str(_hashing))
    sys.exit(0)
import editorial as e


def frame(r):
    def step(key):
        return dict(id=key,receiver="reader",effect="explain "+key,operands=r["pin"],
                    prerequisites="evidence",order="after definition",authority="draft",recovery="hold")
    return e.seal(dict(sources={"s":dict(locator="fixture",span="control")},
        frame=dict(case=r["pin"],receiver="reader",choice="which distinction?",local="read term",
                   root="understand wiki",scope="closed",residual="",depth=0,budget=2,
                   worlds=[dict(id="left",given=["l"],needs=["common","extra"],predicts={"test":True}),
                           dict(id="right",given=["r"],needs=["common"],predicts={"test":False})],
                   steps=[step("common"),step("extra")],checks=[dict(id="test",cost=1,allowed=True)],observations=[])))


def reply(request):
    ctx=request["context"]
    if not ctx:
        return frame(request["subject"])
    phase=request["phase"]
    steps=ctx["additions"] if "additions" in ctx else ctx["premises"]["needs"]
    result={k:"fixture" for k in e.FIELDS[phase]}
    if "operations" in request:
        result["operations"]={op:dict(sequence=[dict(name=n,result="fixture") for n in e.INVARIANTS])
                              for op in request["operations"]}
    if phase=="hecate.enumerate":
        result["draft"]="expanded fixture"
    if phase=="megistus.lower":
        result["sentences"]={k:"Explanation of "+k+"." for k in steps}
    result.update(residuals=[],judgments={k:{g:dict(state="PASS",reason="fixture",sources=["s"])
         for g in e.GATES} for k in [*steps,"@join"]})
    return result


def simulate(r, mutate=lambda req,result:None):
    replies={}
    for _ in range(8):
        state=e.advance(janus,r,replies,{})
        if not state["pending"]:
            return state,replies
        for request in state["pending"]:
            res=reply(request)
            mutate(request,res)
            replies[request["ticket"]]=res
    raise AssertionError("loop")


class Tests(unittest.TestCase):
    def test_census(self):
        entries=e.census()
        core = e.sg.parse((e.ROOT/"tools/edition/core.json").read_bytes())
        self.assertEqual(set(entries), {r["topic"]["id"] for r in core} |
                         {"decompose", "enumerate", "boundary"} |
                         set(e.sg.parse((e.ROOT/"tools/edition/reading.json").read_bytes())["entries"]))
        for record in entries.values():
            state,replies=simulate(record)
            self.assertEqual(state["status"],"UNVERIFIED")
            self.assertEqual(list(state["candidate"]),["common"])
            self.assertEqual(state["janus"]["conditional"]["left"],["extra"])
            self.assertEqual(state["probe"]["check"],"test")
            self.assertEqual(state,e.advance(janus,record,replies,{}))
            for branch in state["branches"].values():
                self.assertEqual(list(branch),list(e.PHASES)[:-1])

    def test_block(self):
        for issue in ["gap","conflict","empty","missing","mismatch","gate","joint","cost"]:
            def change(req,res):
                phase=req["phase"]
                if phase=="janus.frame":
                    q=res["frame"]
                    if issue=="gap":
                        q.update(scope="open",residual="unknown")
                    if issue in ("conflict","empty"):
                        for i in range(2):
                            q["observations"].append(dict(case=q["case"],id=str(i),origin="s",check="test",
                                given=[] if issue=="conflict" else [["r"],["l"]][i],value=i==0))
                    e.seal(res)
                if issue=="missing" and phase=="hecate.recompose":
                    res.clear()
                if issue=="mismatch" and phase=="megistus.lower" and req["context"]["node"]=="left":
                    res["sentences"]["common"]="Different interpretation."
                if (issue,phase) in [("gate","hecate.enumerate"),("joint","joint.converge")]:
                    res["judgments"]["@join"]["Closure"]["state"]="MISSING_EVIDENCE"
                if issue=="cost" and phase=="hecate.reduce":
                    res["reduced"]="a much longer alternative"
            state,_=simulate(record,change)
            self.assertEqual(state["status"],"HOLD",issue)
            self.assertNotIn("candidate",state)

    def test_prefabricated_reduction(self):
        line = "A sentence prepared in advance."
        draft = "For the reader considering RHA, the following detail matters. " + line
        with self.assertRaisesRegex(ValueError, "prefabricated"):
            result = reply(dict(phase="hecate.reduce", operations=e.REDUCTIONS,
                                context={"node":"right", "premises":{"needs":["common"]}}))
            result["reduced"] = line
            e.check_result("hecate.reduce", result, {"hecate.enumerate":{"draft":draft}}, ["common"], {"s":{}})

    def test_reopen(self):
        def qualify(req,res):
            if req["phase"]=="janus.frame":
                res["frame"]["observations"]=[dict(case=record["pin"],id="receipt",origin="s",
                    check="test",given=[],value=True)]
                e.seal(res)
        state,replies=simulate(record,qualify)
        self.assertEqual(state["janus"]["live"],["left"])
        self.assertIn("extra",state["candidate"])
        old=next(iter(replies.values()))
        updated=copy.deepcopy(old)
        updated["frame"]["observations"]=[]
        replies[next(iter(replies))]=updated
        with self.assertRaises(ValueError):
            e.advance(janus,record,replies,{})
        e.seal(updated)
        reopened=e.advance(janus,record,replies,{})
        self.assertEqual(reopened["janus"]["live"],["left","right"])
        self.assertEqual([p["phase"] for p in reopened["pending"]],["hecate.recompose"]*2)
        self.assertNotIn("candidate",reopened)


if __name__=="__main__":
    janus=e.load("janus_core",Path(sys.argv.pop(1)),e.JANUS_SHA)
    record=e.census()["codegen"]
    unittest.main()
