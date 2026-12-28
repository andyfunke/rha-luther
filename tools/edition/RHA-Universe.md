# RHA universe | A research glossary for Lviv Polytechnic

**Can a team of agents preserve a decision made by a customer all the way to the person who pays the bill?** Give two teams the same rules, time and model. Let one team use its usual engineering practice. Ask the other to show where each decision went, which test could expose its loss, and what happened when the assembled program ran. Compare the mistakes both teams let through. That is a reason to study RHA even if you never adopt its software.

## RHA and Constellation

**RHA** stands for **Recursive Healing Algorithm**. It names a family of procedures for examining work, returning a failure to the place that can correct it and examining the result again at the level where it matters. **Constellation** is the current software engineering implementation. A research question about RHA can outlive a particular implementation.

Read [the example](#parking) first. For the skeptical seminar start with [prior work](#precedents). For a project go to [experiments](#experiments) or browse the [research questions](RHA-Research.md). To audit a claim, use the [six judgments](#six-judgments). For a reading agent use [the study protocol](#study). This page grants no authority to install, build or publish anything.

### What is recursive about it?

The [Technological Charter][charter] treats engineering reasoning as work that can itself be specified and examined. Suppose the invoice is wrong. A repairer changes the connector. A reviewer discovers that the test for the connector never reads the invoice. Now the **examiner** is the subject of a second investigation. Repair the test, show that it detects the original defect, then return to the unresolved invoice. A loop that merely asks for another answer can lose that parent question.

The [five invariants][five] describe what happens to the same undertaking as it moves through the system. **Decompose** the visit into duration and fee. **Enumerate** the duties, including their connection. **Recurse** into the disputed test. **Demarcate** what each participant may decide. Establish **convergence** back at the bill. These actions can recur in different orders. The first three questions in [Foundations](#foundations) judge direction, compatibility and attainment.

A useful test of the whole proposal is to replace one named procedure with a cheaper method. Give the substitute the same inputs and authority. If the next participant can still make every required decision reliably, the substitute deserves consideration.

## Parking

A driver parks for eleven minutes. The first ten minutes are free. What does the driver owe?

Two reasonable readers disagree. One grants a free visit only if the driver leaves within ten minutes. The other deducts ten minutes from every visit. At 150 cents per started half hour **both charge 150 cents for eleven minutes**. A passing invoice test conceals their disagreement.

The [Parking specification, rules R01–R07][parking] settles it. After ten minutes the whole visit counts. Only Duration applies grace. Fee charges for each started block of 30 billable minutes, up to 2,000 cents. Here are predictions derived from those rules and a deliberately different policy. These are calculations for study.

| Actual minutes | Authorized billable minutes | Rival billable minutes | Authorized cents | Rival cents | What a bill alone tells us |
|---:|---:|---:|---:|---:|---|
| 10 | 0 | 0 | 0 | 0 | Both allow a free visit |
| 11 | 11 | 1 | 150 | 150 | Rounding hides a disagreement |
| 30 | 30 | 20 | 150 | 150 | Still hidden |
| 31 | 31 | 21 | 300 | 150 | The bill separates the policies |
| 41 | 41 | 31 | 300 | 300 | Agreement returns |
| 420 | 420 | 410 | 2,000 | 2,000 | The cap hides it again |

The **first useful observation depends on where you can look**. Inside Duration, 11 works. At the till, 31 is the first separating whole minute. Change only the start and end times to 23:49 and 00:20. The charge must still be 300 cents. Now the same example also tests midnight rollover.

There is a third possible program. Duration correctly returns 31, Fee correctly charges 300 for 31, but the connector subtracts ten before calling Fee. Both unit suites can pass. The invoice is 150. To distinguish this fault from the rival policy, record Duration's return **and** Fee's actual argument on the same visit. Ask the bot which observation it would buy if each probe cost money.

## Foundations

The first three questions can have different answers. A cheaper test may improve a suite. The owner's duties may still contradict each other. A consistent specification may still ship with a broken connector.

| Term | Meaning | How to challenge it |
|---|---|---|
| Superlativity | Judge a move relative to a starting point, a desired direction and things that must survive. Two moves can remain incomparable. | Adding 31 distinguishes another policy. Does it also fit the time budget and preserve midnight coverage? |
| Coherence | Can one realization satisfy the duties together? A witness establishes possibility. A contradiction can rule it out. A missing premise leaves it open. | Require both a free 10-minute visit and a 150-cent charge for that same visit. Name the conflicting rules. A general executable Coherence operation remains a research goal. |
| Convergence | The required effect has reached the named destination under the applicable conditions, with protected duties intact. State scope and revision. | An invoice of 300 establishes one value. What supports the required route, the cap and the other visits? |
| Demerit | A specific regression measured against an earlier position. | A cap fix raises the ordinary block rate. Record who pays more and why. Missing data alone establishes no regression. |
| Convergence horizon | The boundary within which a claim can be settled with available authority, observations and resources. | If only rounded bills for visits under 30 minutes are visible, the two policies above remain indistinguishable. |
| Corruptibility | Research question about which distinctions a transformation can lose. Its standing as a fourth cardinal operation is open. | Compare how often prose, tables and code preserve “only once” across a handoff. |
| Congruency | Correspondence between duties and realizations in both directions. | Find a test for each requirement, then find authority for each behavior. A correct bill plus an unauthorized surcharge message exposes the reverse gap. |
| Fidelity | Preservation of the authorized meaning through a transformation. | Compare both products directly with R02. Shared agreement can preserve a shared error. |
| Exoconvergence | The requested effect occurs through a route outside the one being credited. | A cached correct invoice survives disconnection of the new calculator. |
| False Flag | A challenge to causal credit. Remove or replace the alleged cause while watching the claimed effect. | If the correct bill persists, investigate caching or another producer before crediting the new one. |
| Harmonic / Superlative Echoance | A property that recurs across candidate arrangements, including rejected ones, and may contribute to success. | Several good repairs preserve the unit on every port. Remove that protection in a controlled comparison before claiming it caused the improvement. |
| Inversion / opposition | Reverse a direction along one chosen axis to generate a contrasting candidate. | Always charge and never charge are opposites. Neither implements the grace rule. |

## From an idea to an obligation

| Term | Meaning | What to inspect |
|---|---|---|
| Commission | The requested work, its limits and the person entitled to settle choices. | Does the shop want a quote, an invoice or actual collection? Each has a different endpoint. |
| Authority | The source entitled to decide a particular question. | Arithmetic can derive 300 from R02 and R04. Only an authorized decision can select the policy while it is ambiguous. |
| Obligation | One duty that can be lost or challenged independently. | Preserve both “count all eleven minutes” and “apply grace once.” |
| Demarcation | Draw a boundary around a responsibility and its dependencies. | Who owns grace? What must cross the boundary? |
| Decomposition | Divide the work while retaining the duties that arise between the parts. | Duration, Fee and their connection require separate attention. |
| Contract | The meanings, allowed inputs, results and failure behavior participants rely on. | An integer may mean elapsed minutes, billable minutes or cents. |
| Port | A concrete point at which a participant provides or requires something. | Identify the argument Fee actually reads and its unit. |
| Producer | The participant that supplies a result. | Duration returns 31. Preserve its identity and revision. |
| Recipient | The participant whose use or experience matters at this boundary. | Fee receives minutes. The driver receives the charge. State which claim you are checking. |
| Join | The connection that must preserve a duty across participants. | Trace the value from Duration into Fee, including any conversion. |
| Recipient effect | The observable consequence at the selected recipient. | Receiving 31 and charging 300 are different observations. |
| ROOT | The commissioned whole, including obligations that no part can discharge alone. | R07 requires an assembled visit charge. A direct call to Fee bypasses that duty. |
| Epoch | A unit that can be built, examined and repaired separately under its contracts. | A faulty connector may need repair even when both neighboring epochs pass. |
| Recursion | Apply the relevant examination again inside a subproblem, then return its result to the waiting whole. | After correcting Duration, show which visit was rechecked and which parent decision resumed. |
| Uberspec | The governing specification supplied for a construction job. | Identify the approved bytes and unresolved questions before attributing a rule to the owner. |
| Jacquard row | A traceable rendering of one rule or branch with conditions, declaration, examples, witness and source. | Follow R01.2 from the overnight rule to the computed duration. One sentence may need several rows. |
| Adverse twin | A nearby case chosen to demand a materially different observation. | Move the departure from minute 30 to 31 and expect a higher bill. |
| Invariant twin | A changed case that must preserve a selected observation. | Shift both times by one minute without changing duration. |
| Positive control | A known conforming case the observer must accept for the right reason. | Check that a valid 31-minute visit actually reaches Fee before trusting its 300-cent result. |
| Census | An independently prepared list of what the result must account for. | Compare R01 through R07 with the delivered rows. An inventory made only from generated tests cannot reveal an omitted rule. |
| Nearest missing predecessor | The immediate capability a blocked recipient lacks. | If the driver must dispute a charge, which breakdown must appear on the receipt? |

## Turning disagreement into a test

| Term | Meaning | What could fool us? |
|---|---|---|
| Enumeration | List the cases implied by explicit axes and constraints. | Three durations × two rollover states gives six combinations before exclusions. Counting six says nothing about execution. |
| Rival | A competing interpretation, implementation or explanation with a prediction. | “Buggy code” predicts little. “Subtract ten at the connector” predicts the actual Fee argument. |
| Prediction matrix | One row per rival and one column per possible observation, filled before deciding what to measure. | Identical rows leave a blind pair. Another copy of the same column cannot help. |
| Witness | A concrete case and observation supporting a precise claim. | An input alone lacks the observed result and its reader. Label predicted and observed witnesses separately. |
| Counterexample | A case that defeats a stated generalization. | Minute 31 defeats “the two policies always cost the same.” |
| Reduction | Remove work while retaining specified distinctions or duties. | Keeping only 31 separates two policies but loses the free boundary. State exactly what survived. |
| Lowering | Translate a higher-level rule into a more directly executable form. | A test using “less than ten” loses equality. Keep a route back to the source. |
| Oracle | The rule or independent procedure used to judge an observation. | A copy of the implementation can duplicate its mistake. |
| Mechanical composition | Assemble parts using decisions already fixed in contracts and rules. | If units are unspecified, silently choosing a conversion makes a new decision. |
| Fabrication jig | Shared construction machinery that gives several products the same structure. | A single wrong template can align the tests and program against the owner. |
| Negative construction | Daedalus starts with a blocked effect and infers what the design must supply. Try the existing route, locate the nearest missing condition and test a proposed change. | A bill cannot locate the deduction. Could a trace of the Fee input and Duration return settle it without redesigning either function? |
| Corruption | An introduced change that violates a named duty. | Prove the change matters on a reachable input before scoring detection. |
| Lawful variation | A change that the contract permits. | Equivalent rounding arithmetic should survive. Rejecting every change gives misleadingly high detection. |
| Frozen tests | Checks whose identity is fixed for the comparison. | Freeze prevents moving the target during repair. The original tests can still be wrong. |
| Born red / born green | Early TestGen screening for whether a test should fail or could already pass with functionality absent. | A missing import can also make a test fail. Inspect the failure reason and challenge the finished code. |
| Expansion | Expose a missing condition, dependency or alternative that changes the claim being tested. | Add overnight visits because the calculation changes. Explain which cases the new axis requires. |
| Determination through reduction / Fit | Discard candidates contradicted by evidence, then group survivors by their observable behavior on the supplied inputs. | Three named programs yield two invoice behaviors over the full domain. What happens if the only input is 11? |
| Consequential collision | Histories indistinguishable to the decision maker require incompatible answers. | B and C collide for fault localization. They agree for the task of quoting a bill. |
| Decoder | A rule recovering an allowed answer from a reader’s available information. | Could a perfect reader succeed with this view? Settle that before comparing model accuracy. |
| Interaction coverage | Associate each executed case with the joint factor values it actually exercised. | A midnight test and a cap test separately leave their combination unobserved. |
| Minimum suite | The smallest selection covering a declared finite set of duties under specified constraints. | A suite can be irreducible by single deletions while a different smaller suite exists. |
| MechanicalGen | Produce the portions already determined by the input and expose any choice still requiring judgment. | Compute a block count from a settled rule. Ask who sets the rate. |
| ArtifactGen | Select explanatory material against explicit reader duties. | Can the reader both find the fee rule and use it on an unseen example? |
| Artifact credit | A specific passage or combination of passages earns credit for a particular reader outcome. | If the question needs the rate and the grace rule, measure the reader with each passage separately and with both together. |

## Who does what

A **Patron** names a procedure with a subject, inputs, permitted actions and a return. Specify what the next reader can do with that return. One host can serve several roles. A name in the [module register][map] establishes availability at a particular revision. To say that a role acted, find its input, actual invocation, return and the decision that used it. The [Workshop][workshop] and [construction schedule][legis] give the same name different assignments.

| Term | Assignment | Look for this result |
|---|---|---|
| Chiron Constellation | Entry wrapper that binds the pinned procedures and available host actions. | Which procedures were actually ready? |
| Host | The environment that provides tools, storage and intelligence for assigned operations. | What could it execute, and which actions were unavailable? |
| Workshop | Develop an unsettled premise with the owner before construction. | A precise owner question or a reviewable draft. Approval and permission to build are separate decisions. |
| SpecGen | Govern movement between specification steps and route finite comparisons. | Which answer changed the draft or sent it back? |
| Daedalus | Work backward from the required effect to the missing condition or design change. | Starting at the till, where could ten minutes disappear? |
| Janus | Challenge a choice with a material rival and a way to distinguish them. | Which prediction would reverse the decision? |
| Triple Hecate / Hecate | Expand obligations and examine what must survive reduction. In construction TestGen it writes case sentences for features and ROOT. | Which source duty would disappear if this sentence were dropped? |
| Archimedes | Mechanically compare finite predictions or track coverage by witnesses. | Which pair remains blind under the supplied observations? Who supplied those predictions? |
| Trismegistus / Megistus | Translate and challenge work across levels of detail at designated crossings. | Can a concrete check be traced back to the governing duty? Which correction returned? |
| Jacquard | Organize rules, dependencies and observable cases into rows. | Can another reader recover the original condition and its boundary cases? |
| Genesis | Construction host for approved new local Python applications. | Find the feature cards, working application and delivery disposition. Distinguish the separate two-fixture recovery exercise. |
| One-shot factory | One authorized commission can start a process containing many internal actions and repairs. | How many requests did the owner make, and how many attempts did the system need? |
| Legis | Compile the authorized work and its dependencies into an execution order. | Which prerequisite makes the next step eligible? |
| Rail | A prescribed order with conditions, branches and returns. | Compare the scheduled route with the recorded one. |
| Horus / Nexus / Superrunner | Supervise dispatch, collect evidence and settle the assembled work. | Which ticket was issued and which accepted return released dependent work? |
| Ada Lovelace / Ada / Lovelace | Examine intermediate state and consume returns against the obligations still owed. | After a detour, which exact caller resumes and what remains open? |
| TestGen | Turn approved case sentences into executable checks, including whole-product checks. | Follow a sentence number into a frozen test and its actual result. |
| CodeGen / Featuregen | Build a candidate feature from its admitted scope and tests. | Does the candidate expose the required ports? A feature can start when its own tests are ready. |
| Oracle Compiler | Derive expected observations from supplied rules. | Which expectation came from an independently checked premise? |
| Wiring | Connect actual producers and consumers when both are ready. | Observe the value crossing the live connection. |
| Parallax | Compare the same obligation on both sides of a crossing. In TestGen, check that admitted tests still correspond to the retained sentences. | The source file changed. Did the packaged application load it? Preserve the identity of each use. |
| Ariadne | Investigate surviving failures and assign responsibility from the available evidence. | Did the error originate in Duration, the connector, Fee or the examination itself? |
| Chiron ledgers | Record events and measurements. | Can the recorded event be joined to the relevant ticket and artifact? |
| Supergit | Relate revisions, identities, dependencies and replay evidence. | Which old findings still apply after a change and which must be reopened? |
| Positive Janus | Construct plausible alternatives that would change a pending decision. | What would a deductible policy predict at 31 minutes? |
| Negative Janus | Preserve the premises of a claim and search for a case defeating its conclusion. | Keep both unit suites green and change the connector. Does the bill still follow? |
| Regress | Work backward one necessary step from the obstructed decision. | What must the dispute handler know before choosing a repair owner? |
| Upward challenge | Reconstruct the parent claim from what each child actually did. | Can every component pass while an outdated version is loaded? |
| Interpolate | Ada binds the waiting caller and operands, orders dependencies and selects an eligible next action. | Which result must return before the interrupted visit can be settled? |
| Governor | A controller uses observations to regulate what can happen next. Ada governs continuation under the applicable rules. | Which observation changed the next action? A fixed sequence alone provides no evidence of feedback. |

## What the Patrons exchange

Suppose an owner says, “Ten minutes free.” The following [six exchanges][transfers] illustrate how a reviewer can tell which operation did useful work. They are design examples. A schedule may need only some of them.

| Sender → recipient | What goes across | What must come back |
|---|---|---|
| Hecate → Janus | Two readings of grace and the duties both preserve | The common work, the disputed choice and a separating example at minute 31 |
| Janus → Hecate | Evidence that an 11-minute invoice hides the difference | A revised set of cases retaining 11 for Duration and 31 for the bill |
| Hecate → Daedalus | A missing duty to identify where the deduction occurred | A proposed observation point and its effect on diagnosis |
| Daedalus → Hecate | A proposal to record both sides of the join | A check of whether each observation is needed for the actual question |
| Janus → Daedalus | B and C have indistinguishable bills despite different causes | A way to distinguish them, such as recording Duration’s return at 31 |
| Daedalus → Janus | A claim that this new observation identifies the defective component | A challenge using a stale observation from another visit, or a reason the design excludes it |

**Why direction matters.** A bot given only “Hecate and Janus” cannot tell whether to propose an alternative or revise the coverage. Adding the sender resolves that ambiguity for this pair. If several visits are pending, the sender still cannot tell us which visit to resume. Preserve the caller, occurrence and revision with the return.

### Follow one continuation

The driver disputes a 150-cent bill. Horus has the visit ticket. Ada finds that the Fee input is 21 but the Duration return is missing. The dispute stays open while a separate cap check finishes. A trace then arrives showing 31 from Duration. Before resuming, check that it belongs to this visit and revision. If it does, inspect the connector. If it belongs to yesterday’s visit, the missing evidence remains missing.

This is a [feedback control][control] question. The disputed ticket is the state under examination. A trace is an observation. Resuming or holding the caller is the action. A delayed observation may lead to the wrong action. To investigate, hold the program fixed, delay one return and measure wrongful resumptions. The analogy alone establishes no stability guarantee.

## Evidence and repair

| Term | Meaning | Audit question |
|---|---|---|
| Occurrence | One use of a rule or action at a particular place in a run. | Two visits use the same function. Whose bill does this return belong to? |
| Ticket | Identity assigned to a particular request before its effect. | After interruption, did this request already take effect? |
| Receipt | A record linking work to an outcome at a particular boundary. | Does it record dispatch, return, consumption or acceptance? Cite only the stage it records. |
| Consumption | A recipient actually uses a supplied result. | Can you trace the input into a decision or change it and observe the predicted difference? |
| Continuation | The suspended caller, remaining work and conditions for resuming it. | Can the repaired result find the correct waiting visit? |
| Wright Brothers | Defer a blocked caller while independent work proceeds. | Which matching prerequisite can wake it? |
| Self-healing / Healing | Locate a failure, correct its cause and re-examine affected behavior under the governing duties. | Did the fix change the rule, weaken the test or introduce another fault? |
| Flash Healing / Flash Heal | Target a substantiated fault at its responsible branch and reopen affected readers. | Which evidence became invalid because of this exact change? |
| Rollback | Restore an earlier accepted state when a change fails. | Were downstream results restored or invalidated too? |
| Replay | Repeat a defined examination with identified inputs and conditions. | Which parts were newly executed and which outputs were supplied from an earlier run? |
| False Battery | Independent challenge required for release of the candidate snapshot. | Does the verdict identify the exact artifact being offered? |
| Recursive Test Battery | Separate project for controlled examinations of software and its examiners. | In a fault trial a pass may mean the examiner detected a bad product. Read the trial's scoring rule. |
| Telemetry | Recorded measurements of execution, resources and outcomes. | Are retries, held jobs, missing token counts and human effort visible? Unknown cost is never zero. |
| Recursive qualification | Apply the same applicable duties to each descendant that claims the same capability. | Creating a child establishes a parent action. Can the child itself deliver under examination? |
| Tombstone | Retained identity of a failure or unresolved duty across attempts. | Did the original case pass again, or did its row disappear from the report? |
| Masking and emergence | Two faults together can hide individual symptoms or create new ones. | Compare failure identities in the combined run with the union of the individual failures. |
| Instruction order and observed order | Separate the general description, the compiled order for a job and its actual sequence of events. | For one feature, compare the test freeze with its Build ticket. Concurrent events in another feature cannot establish that order. |

**Read a real record.** The [recovery report][recovery] describes two prepared commissions. Parking trial c05 had five initial failures and eleven failures on a partial rerun. Delivery was held. Trial c06 returned to 76 green checks on the full run and recorded 33 independent checks. Open the [compact evidence][records] and compare their identifiers, frozen tests and outcomes. The partial and full runs have different denominators. These are published fixture observations. They cannot estimate the chance of repairing an unfamiliar application.

## Six judgments

The [six judgments][gates] apply to one claim at a time. Try them on “Our checks distinguish all three parking programs and identify where grace was applied.” Give students only the invoices first, then add the Duration return. Ask which verdicts change.

| Term | Question | Parking examination |
|---|---|---|
| G1 · Necessity | Which part makes an indispensable difference within the proposed set? | Remove the Duration observation. B and C become indistinguishable from the remaining invoices. |
| G2 · Sufficiency | Can all the stated conditions hold while the claim fails? | Duration and invoice at 31 identify these three defined programs. A fourth that fails only at midnight falls outside that result. |
| G3 · Discrimination | Can the examiner reject a consequential error and accept a permitted variation for the right reasons? | Accept 300 at 31, detect 150 and accept the same 300 after a time shift that preserves duration. |
| G4 · Composition | Do the parts preserve their duties in the assembled system? | Record Duration’s output and Fee’s input for the same visit. Test duplicate application of grace. |
| G5 · Reconstruction | Can another reader recover the behavior from evidence and compare it with the original promise in both directions? | Give a reviewer the trace without the design narrative. Ask where grace occurred and which clauses remain unobserved. |
| G6 · Closure | Are all applicable duties settled together for this scope and revision? | Reconcile every promised case with its current result. A missing overnight check prevents closure for all visits. |

A **PASS** needs a bounded claim and current support. **FAIL** records a contradiction. **OPEN** preserves an unresolved decision. **MISSING_EVIDENCE** identifies an absent observation. **STALE** marks evidence from a state that no longer supports the decision. Five favorable judgments cannot settle the sixth.

### Transfer exercise | The print shop

The [duplex example][duplex] charges seven cents per physical sheet. Three pages require two sheets and cost 14 cents. Use two pages as the adverse twin (7 cents) and four as the invariant twin (14 cents). A correct checker accepts all three correct answers. “Adverse” means the observation must change. Rejecting the two-page input would itself be a defect.

Now give billing the page count directly. It returns 21 cents for three pages even though each function works on its own. Ask students to explain why the error resembles Parking C and to design a probe that detects both mistakes without hard-coding either price.

## Wider research vocabulary

These terms connect the study to adjacent investigations. Presence here carries no implication that the current scheduler invokes them.

| Term | Research meaning | First question |
|---|---|---|
| RRA | Recursive Research Algorithm. Turn an unresolved finding into a narrower investigation and bring the evidence back to the original question. | Which possible result would change the parent conclusion? |
| RHSA | Recursive Healing Source Algorithm. A separate project concerned with sources and evidence. | Is a cited result about software construction or source investigation? Keep the populations separate. |
| Canary | Challenge an examiner with controlled faults and permitted changes. | Can the examiner both catch a missing cap and tolerate equivalent arithmetic? |
| Reaper | Diagnose a collection of failures, including multiple causes that mask one another. | Which next retest would separate a common cause from two independent faults? |
| Quipu | Refer to a canonical subject at many positions while retaining the identity of each use. | Can two callers share one rule and still receive separate returns? |
| Loom notation / prism | Study how to give a reader a limited view of a larger structure while preserving consequential relationships. | Can the reader still recover who applies grace and who must never apply it again? |
| Semantic compaction | Reduce representation cost while preserving decisions a reader must make. | Did the shorter prompt increase clarification, retries or wrong bills? |
| Bloom | Investigate reuse and expansion of previously useful distinctions. | When a policy changes, which stored cases add information and which have become misleading? |
| ResearchGen | Proposed comparison of generated investigations with a fixed research procedure. | Does the generated design find decisive cases on unseen tasks at the same cost? |
| CRA | Cascading Reasoning Algorithm. Expand possibilities, contract them against evidence and reopen the relevant question if a residual remains. | Can the same procedure settle an inconsistent inventory record outside software construction? |
| Recursive Healing Search Algorithm | An engineering use of the initials RHSA for a search system. Preserve the source document’s expansion when citing it. | Is the author discussing source qualification or a particular retrieval and evaluation system? |
| Loom | A local interface project for commissioning and inspecting Constellation work. Its name also appears in research on notation. | Which actions belong to the interface and which depend on the underlying harness? |
| Atlas | Investigate what can be learned from a reduced representation of an existing program. | Can a student reconstruct the dependency that explains a wrong bill? |
| Obviate | A proposed way to remove a repeated decision by changing the arrangement that forces it. | Does a single authoritative conversion eliminate repeated interpretation without increasing mistakes elsewhere? |
| Track | A reusable representation produced once and interpreted by several readers. | Can the test generator and the reviewer read the same rule without losing caller-specific context? |
| Incremental insertion | Place a new candidate among established comparisons while preserving incomparability. | Can we rank a faster but less reliable method without an agreed tradeoff? |
| Superlative generation | Evaluate a generated artifact by what it enables the next participant to accomplish. | Does a longer request reduce total cost per accepted result by preventing a second repair? |

## Precedents

### Has someone already done this?

**Yes, for much of the machinery.** Even the combination of several agents, tests, code and revision has direct predecessors. The useful comparison asks which failures a particular arrangement prevents, what evidence it preserves and what it costs. The following is a starting bibliography. It cannot establish priority for the entire system.

| Claim to examine | Work to read first | Fair comparison for RHA |
|---|---|---|
| Agents can organize software work into prescribed roles | [ChatDev](https://arxiv.org/abs/2307.07924) and [MetaGPT](https://arxiv.org/abs/2308.00352) organize collaborative development into explicit phases or procedures. | Give both teams identical requirements and tools. Break one cross-feature connection. Count silent acceptance and time to localize it. |
| A programmer can work with a test designer and executor | [AgentCoder](https://arxiv.org/abs/2312.13010) already separates these roles and iterates on feedback. [ChatUniTest](https://arxiv.org/abs/2305.04764) studies generation, validation and repair of tests. | Retain role separation in both groups. Add only the trace from an owner rule to its actual reader. Does a shared misunderstanding survive? |
| The consumer should define what matters at an interface | [Ian Robinson on consumer-driven contracts](https://martinfowler.com/articles/consumerDrivenContracts.html) describes provider obligations derived from consumers. | Start with good consumer contracts and integration tests. Measure any extra value of observing a particular live handoff. |
| A small test set can expose consequential interactions | [NIST SP 800-142](https://csrc.nist.gov/pubs/sp/800/142/final) develops combinatorial testing. | Compare interaction coverage and rival separation at equal suite size. Test on faults omitted from both designs. |
| An examiner can be tested by damaging the program | [PIT](https://pitest.org/) implements mutation testing. | Compare ordinary mutants with domain-specific handoff faults. Include permitted changes and identify equivalent mutants before scoring. |
| A history can describe production and use | [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) already models entities, activities, generation, usage and derivation. | Encode one run in PROV first. Specify any missing decision rule for reopening evidence. A new name for an expressible relation adds little. |
| A green repair may be wrong | [A study of overfitting in LLM repair](https://arxiv.org/abs/2511.16858) investigates failures on hidden tests. [A SWE-bench study](https://arxiv.org/abs/2503.15223) examines apparently solved issues. | Hide an independently authored suite from every repairer. Compare regressions, rejected valid fixes and cost per genuinely repaired task. |

### What exactly healed?

The [earlier recovery survey](https://andyfunke.github.io/rha-luther/master.html#article-automated-recovery) supplies a useful historical test. State what was restored before comparing systems.

| Property restored | Earlier approach | Experiment that separates the claims |
|---|---|---|
| A legitimate system state | [Dijkstra on self-stabilization](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD391.html) | Perturb state under a declared fault model. Does the system return to the allowed region and remain there? |
| An acceptable result after a failed attempt | [Randell on recovery blocks](https://www.inf.pucrs.br/~zorzo/cs/system-structure-for-software.pdf) | Restore a checkpoint and try a different implementation. Deliberately weaken the acceptance test and measure wrong results that escape. |
| A changed program | [Weimer and colleagues on automatic patch generation](https://www.cs.cmu.edu/~clegoues/docs/legoues-icse09.pdf) | Restart from clean inputs with the patch installed. Does the failure recur on a hidden case? |

A restarted worker can restore availability while the original defect persists. A corrected invoice can settle one dispute while tomorrow’s customer still receives a wrong bill. Choose the restoration claim first, then select the baseline.

### Why should I consider this?

For a **developer**, try the smallest useful move. When two implementations pass the same example, ask for the first input on which they disagree at the actual user interface. For a **researcher**, RHA supplies named places where a decision could be lost and interventions that can isolate the loss. For an **adopter**, the case is strongest where an incorrect success is expensive and the work crosses several boundaries. On a small deterministic calculation a direct independent test may settle the matter more cheaply. If ordinary contracts and tests deliver equal protection at lower cost, keep them and report that result.

## Experiments

### First lab | What can the observer know?

Use the three programs in [Parking](#parking). Call them A (authorized), B (deduction in Duration) and C (deduction in the connector, floored at zero). All use the same Fee function. Fill this matrix before running anything.

| Program | Duration at 11 | Invoice at 11 | Duration at 31 | Fee input at 31 | Invoice at 31 |
|---|---:|---:|---:|---:|---:|
| A | 11 | 150 | 31 | 31 | 300 |
| B | 1 | 150 | 21 | 21 | 150 |
| C | 11 | 150 | 31 | 21 | 150 |

**Exercise.** Select the fewest columns that identify all three programs. Then allow only invoices and any number of visits. Can you still identify all three?

**Answer.** Duration at 31 and invoice at 31 suffice. Every single column has a tie. B and C feed identical minutes to Fee for every valid visit, so even every possible bill leaves them tied. This is a proof about these defined rivals. An unfamiliar fourth program may match every column. Ask one group to construct it and another to find the missing observation.

### When a better model cannot help

Group histories by everything the reader can see at decision time. If each history requires exactly one answer, a correct deterministic reader exists on this finite population precisely when each group requires one common answer. Necessity follows because a reader returns the same answer for identical inputs. For sufficiency, assign that answer to each distinct input. This establishes the existence of a lookup rule on the supplied histories. It says nothing about whether a trained model learns it or generalizes.

If several answers are lawful, intersect the allowed sets across the **entire** group. For example, three indistinguishable requests allow {A, B}, {B, C} and {A, C}. Every pair has an answer in common. No answer satisfies all three. A pairwise test alone would miss the obstruction. See the [decoder study][decoder].

### Second lab | Two faults can hide one another

Run the same frozen checks on a clean program, fault X alone, fault Y alone and both together. Keep the identities of newly failing checks. Suppose X fails checks 1 and 2, Y fails 3, and the combination fails 1, 3 and 4. The total is still three. **Check 2 was masked and check 4 emerged.** Compare the combined set with the union of the single-fault sets in both directions. Inspect the actual failure reasons before attributing a cause. These numbers are illustrative. The [paired-fault study][paired] points to recorded examples.

### Reading a benchmark

The [mechanical generation exercise][assay] reports 793 feature tests and 122 whole-product tests across ten specifications. That gives 915 passing tests. The same exercise reports 168 subprocesses and 13 generator variants for which a distinguishing example was missing. These counts answer different questions. Ask a team to find a separating case for one surviving variant or state what prevents a decision. Check the [original qualification data][qualification] before drawing conclusions about coverage. The exercise leaves the cost of authoring those specifications open.

### Follow-up projects

| Project | Design and deliverable | What would weaken the case? |
|---|---|---|
| 1. Which observations should we buy? | Compare random, boundary, pairwise and rival-selected cases under the same probe budget. Release a matrix of cases, hidden faults and surviving pairs. | Rival selection wins only on faults its author already knew. |
| 2. Do independent agents make independent mistakes? | Give two agents the same flawed intermediate summary. Give a third the original rule. Vary access to the source separately from model choice. Publish a joint error table. | Access to the source explains all the benefit attributed to extra roles. |
| 3. Can evidence safely survive a change? | Change the grace threshold, then separately rename a local variable. Compare selective replay with a full rerun on each revision. Publish every wrongly retained result and the work saved. | A stale acceptance survives, or tracking dependencies costs more than rerunning. |
| 4. Can a repair preserve the rest of the product? | Seed isolated and paired faults. Hide boundary cases from the repairer. Compare direct repair with diagnosis plus targeted repair. Release first failures, attempts, held work and hidden outcomes. | The procedure closes more visible failures but creates more hidden regressions. |
| 5. Can a bot study this wiki accurately? | Compare plain prose, glossary entries and entries plus source passages. Hold facts and retrieval budget fixed. Ask unseen questions about authority, blind pairs and delivery. Publish answers with blinded grading. | The bot learns the names but still credits an unobserved action or fails to abstain. |

**Common protocol.** Choose the primary outcome and acceptable cost before seeing results. Pair runs by task and model version. Randomize order, isolate contexts and repeat stochastic runs. Keep task families separate between development and evaluation. Give every method the same tools, time and opportunity to ask the owner. Preserve all attempts, including timeouts. Grade against an independently prepared answer key. Report counts by task, paired differences and uncertainty. Repeated runs on one task do not create new independent tasks.

**Score both kinds of error.** Divide accepted faulty candidates by all known faulty candidates. Divide rejected lawful candidates by all known lawful candidates. Report holds and missing verdicts separately for each population. Also report correct deliveries per commissioned task, total model usage, elapsed time and human minutes. A system that holds everything can have zero false acceptances and deliver nothing.

## Study

Give a reading agent this page and the cited source passages. No installation is needed.

> Answer in ordinary engineering language first. Identify the RHA term and its nearest established analogue. Cite the section, rule or ticket that supports each factual claim. Label each claim as definition, procedure, recorded observation, deduction or hypothesis. Give one rival explanation, an observation that would distinguish it and one conclusion the evidence cannot support. If the source is absent, say exactly which record is missing. Treat the proposed experiments as unrun.

| Seminar question | Minimum defensible answer |
|---|---|
| Is RHA just test-driven development with agents? | Explain the overlap. Identify one additional claim about a handoff or recovery and propose a comparison that keeps test-first development in both arms. |
| Did Hecate run because it appears in the register? | Find an invocation for the named job. A count supports activity. To claim influence, trace the returned case into a consumed test. |
| Can a coherent program charge the wrong amount? | Yes. A consistent deductible policy can violate the authorized rule. Give the 31-minute witness. |
| Did the new calculator produce the correct invoice? | A correct amount alone leaves caching open. Trace the occurrence and perturb the alleged producer under controlled conditions. |
| Does c06 prove reliable autonomous repair? | Identify the prepared fixture, observed recovery, missing population and independent evaluation needed. |
| What would justify dropping a Patron? | Remove its contribution while preserving the baseline's information and budget. Check hidden failures, lawful variation, cost and uncertainty across tasks. |

## Research routes

Start with one decision the reader needs to make. Each route leads to a question in the [research companion](RHA-Research.md), where the original proposal identifiers are retained.

| If your question is… | Start here | Bring back |
|---|---|---|
| Can the bot know the answer? | [Observation sufficiency](RHA-Research.md#decoder) → [Prisms](RHA-Research.md#projection) | Two indistinguishable histories and the smallest extra field that separates them |
| Can we trust a shorter suite? | [Interactions](RHA-Research.md#interactions) → [Minimum suite](RHA-Research.md#minimum) | A case-to-duty table with exclusions and any uncovered tuple |
| Did the repair cause the improvement? | [False Flag](RHA-Research.md#falseflag) → [Attribution](RHA-Research.md#attribution) | A controlled removal and the observed recipient outcome |
| Why did one run hide a failure? | [Paired faults](RHA-Research.md#paired) → [Reaper](RHA-Research.md#reaper) | Failure identities and a retest that distinguishes rival causes |
| Does the procedure pay for itself? | [Allocation](RHA-Research.md#allocation) → [Economics](RHA-Research.md#economics) | Total cost including unsuccessful attempts, review and repair per accepted result |

The arrows suggest a seminar reading order. For the original research dependencies, follow the links attached to each proposal.

## Source guide

This edition uses [Constellation at 790dfba][map]. The [entry contract][entry] describes permissions and roles. [Workshop][workshop], [Legis][legis], [Parallax][parallax] and [Healing][healing] give route-specific instructions. [Parking][parking] supplies the arithmetic. The [recovery report][recovery] and [data][records] describe bounded past runs. The [Recursive Test Battery](https://github.com/andyfunke/recursive-test-battery) is separate. The foundational vocabulary and wider research questions are teaching interpretations. The comparisons, rival programs and five follow-up projects are seminar proposals. A procedure document establishes intended behavior. A run requires its own evidence.

The [earlier compendium][master] supplies the Charter, operational vocabulary, judgments and research proposals. The [source index](RHA-Sources.md) preserves topic identifiers and connects each entry to a related reading. The [bot glossary](RHA-Universe.jsonl) contains one record per entry. The [research records](RHA-Research.jsonl) keep open questions separate from results.

[map]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/README.md
[entry]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/skills/chiron-constellation/SKILL.md
[workshop]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/skills/chiron-constellation/references/workshop.md
[legis]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/skills/horus/references/legis.md
[parallax]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/skills/horus/references/panoptic.md
[healing]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/skills/chiron-constellation/references/healing.md
[parking]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/tests/rows/parking.md
[recovery]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/recovery/README.md
[records]: https://github.com/andyfunke/constellation/blob/790dfba4fca39c3a4ecb91bb31d622e11b679fd7/recovery/evidence.json
[master]: https://andyfunke.github.io/rha-luther/master.html#contents
[charter]: https://andyfunke.github.io/rha-luther/master.html#article-rha-techno-charter
[five]: https://andyfunke.github.io/rha-luther/master.html#article-principles
[transfers]: https://andyfunke.github.io/rha-luther/master.html#article-transfer-register
[control]: https://andyfunke.github.io/rha-luther/master.html#article-control-theory
[gates]: https://andyfunke.github.io/rha-luther/master.html#article-gates
[duplex]: https://andyfunke.github.io/rha-luther/master.html#rail-duplex
[decoder]: https://andyfunke.github.io/rha-luther/master.html#article-decoder
[paired]: https://andyfunke.github.io/rha-luther/master.html#article-paired
[assay]: https://andyfunke.github.io/rha-luther/master.html#article-assay
[qualification]: https://github.com/andyfunke/recursive-test-battery/blob/6f0c65bed6aa5f5a958358c0aec21f3ff9f9fa59/evidence/regeneration.json
