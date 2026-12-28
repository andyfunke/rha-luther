# Congruency, Fidelity and Reliability

## The subject of reliability

The subject of reliability in RHA is the fulfillment of the commissioned undertaking through the transformations by which it is realized.

For software engineering, those transformations may include the development of a specification, architecture, construction plan, tests, implementation, assembled product and delivered behavior.

Each transformation possesses an opportunity to preserve, omit, corrupt or introduce information.

A satisfactory account of reliability must address the relationships between these artifacts and the authority from which they derive.

## Congruency

Congruency is the correspondence between applicable obligations and their realization in related engineering artifacts.

An examination of congruency may investigate:

- Whether each applicable specification obligation possesses a corresponding realization.
- Whether each consequential implementation behavior possesses applicable authority.
- Whether the architecture preserves the dependencies necessary to fulfill the specification.
- Whether tests examine the behavior assigned to them.
- Whether constituent interfaces agree under the conditions in which they interact.
- Whether the assembled implementation preserves the relationships established between its constituents.

Congruency must be examined in the directions necessary to discover both omissions and unauthorized additions.

## Fidelity

Fidelity is the preservation of consequential meaning, distinctions, constraints and intended effects through the transformations of an undertaking.

An examination of fidelity may investigate:

- Whether the specification expresses the intention of the commissioner.
- Whether decomposition preserves the duties of the parent.
- Whether reduction preserves consequential distinctions.
- Whether substitutions preserve the conditions under which the original result was required.
- Whether successive revisions preserve previously protected obligations.
- Whether the delivered behavior realizes the effect for which the undertaking was commissioned.

Fidelity requires the preservation of a relationship to the originating authority and intended recipient.

## The propagation of error

A succession of engineering artifacts may exhibit internal congruency while preserving a common error.

A defective interpretation may be admitted into a specification.

An architecture may faithfully express that interpretation.

Tests may accurately examine it.

An implementation may satisfy those tests.

The resulting artifact may fail the commissioner.

The agreement of the downstream artifacts establishes the consistency of their shared interpretation. The fidelity of that interpretation remains a separate question.

This possibility supplies one of the principal reasons for including specification development within the engineering reliability undertaking.

## The insufficiency of isolated success

| Observation | What the observation may establish | What remains to be established |
|---|---|---|
| A specification exists | A description has been produced | Its sufficiency and fidelity |
| Every requirement has a test | A correspondence has been recorded | Whether each test examines the consequential behavior |
| Every test passes | The implementation satisfies the exercised assertions | Whether the assertions are adequate |
| Every component functions | Constituent behavior has been observed | Whether their composition fulfills the parent undertaking |
| The product builds | A construction procedure succeeded | Whether the artifact functions in its destination |
| The product has been delivered | Transfer has occurred | Whether the intended recipient experiences the required effect |
| An agent reports completion | A producer has made a completion claim | Whether independent evidence supports the claim |

These observations may constitute valuable evidence.

Their authority is limited to what they establish.

## The relationship to CI/CD

Continuous integration and continuous delivery provide valuable mechanisms for constructing, examining, integrating and delivering software.

Those mechanisms can execute substantial portions of a reliability procedure, including sophisticated examinations of requirements and behavior.

RHA addresses the additional questions of how the obligations were derived, whether their derivation preserved the commission, whether the population of examinations is sufficient, which transformation introduced a discrepancy and what operation is responsible for correcting its cause.

A CI/CD system may participate in the realization of RHA.

The successful execution of a delivery pipeline establishes only the claims supported by its actual examinations.

## Reliability through correction

When a discrepancy is discovered, the objective is to identify the earliest consequential cause that can be supported by the available evidence, correct the responsible condition and reexamine the affected result.

The location at which a discrepancy becomes visible may differ from the location at which it originated.

The evidence supporting earlier success must remain available for comparison.

A correction may reopen obligations previously believed to be fulfilled.

The system must preserve those reopened obligations until their disposition is established.

## Convergence

Convergence occurs when the intended recipient experiences the required effect for the applicable occurrence under the approved conditions with protected obligations intact.

Claims of convergence must identify the subject, revision, recipient, conditions, observation and remaining limitations.

Convergence at one level of an undertaking does not automatically establish convergence at a parent level.

The complete reliability proposition therefore joins specification fidelity, implementation congruency, examination, correction and observed fulfillment.

### Canonical relationships

- Convergence `[luther:ed2b1ed459b9a72b13c1]`
- Self-healing `[luther:ca046d285597fa83fbb6]`
- Authority and evidence `[luther:c28bb63abf1be8c3fafd]`
- False Flag `[luther:c2598d2fb9416a1cfa03]`
