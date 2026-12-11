# First draft answer: deterministic delivery for integration work (v0.2, 2026-11-28)

Status: **concept** · Purpose: reference only, not a conclusion · Owner: Suddha

## 1. Premise (Suddha)
- Integration architecture, design and delivery is **largely deterministic**: patterns, protocols, adapters, mappings, standard flow steps, naming and error-handling conventions.
- So the answer is not "let AI generate everything from intent", and not "go back to eight people".
- We **drive the work through specs, visual tools and technical-spec handovers**. Each actor gets tools (**not necessarily AI**) that produce **uniform output for the next level**.
- The final generation step becomes **deterministic and traceable**.

## 2. The chain (draft)
```
Intent ──▶ L1 High-level design ──▶ L2 Technical spec ──▶ L3 Generation ──▶ L4 Test & deploy
           business + architect      designer / developer   deterministic       owners' tests,
           visual tool, patterns     spec template,          builder:            human gate
           → uniform HLD spec        validator               same spec → same    before prod
                                     → uniform tech spec     artefact
```
- **Uniform handover:** each level's output is structured and machine-readable. It is the only input to the next level.
- **Tools per actor:** visual modeller, pattern catalogue, spec templates, completeness validators. AI is optional: it drafts and checks *inside* a level and never skips a level.
- **Generation:** a deterministic builder (templates/code) turns the technical spec into artefacts, for example iFlows and APIs.

## 2b. Visual decisions for people, text for machines (Suddha, v0.2)
- **Observation:** long, well-written specs are hardly read carefully today, whether a person or an AI wrote them. Delivery people aren't legal professionals, and text is boring to read and to write. *Legacy wall of text = AI wall of text: same effect.* (Practitioner observation; not yet backed by a source.)
- **So the spec is not written, it is built:** humans make decisions through **visual, guided tools** (for example Pattern Bench and Registry). Those tools capture each choice as structured data.
- **Two channels:**
  - **Human channel:** visual, guided, decision-sized, early in the delivery cycle.
  - **Machine channel:** handovers between tools, processes and AI can be long, detailed text or structured data that humans don't need to follow.
- **Why ownership still holds:** people know the decision and the reasoning from their own actions. They don't need to read it back afterwards.
- **Shift:** in the early delivery steps, move from "loads of text for humans" to "visual, guided decision making".

Pushback on 2b (to test):
1. **Visual can tire people too:** too many screens and clicks is fatigue in another form. It still needs the decision budget (P18) and decision tiers (P17).
2. **"Don't need to read" ≠ "can't read":** the machine-channel text must stay inspectable on demand for audit and incidents (P6, P9).
3. **Actions show *what*, not always *why*:** at critical decisions the tool may need to capture a one-line reason, or a choice from a list of reasons, so the why survives a team change.
4. **Status of the tools:** Pattern Bench and Registry, exists / prototype / concept? To confirm.

## 3. Why this answers the fallacy (our thesis)
| Problem in the film | How the chain addresses it |
|---|---|
| Wall of output to review | People decide at spec level (small, structured) and don't read generated code |
| Lossy round trip | No summarising of output: same spec → same artefact, diffable |
| Hidden 2% | Shows up as **spec gaps** that a validator flags (missing case, missing owner) and doesn't stay buried in code |
| Orphaned decisions | Every spec field has a level and an owner; every artefact element traces back to a spec line |
| Scapegoat approver | The approver signs the spec they shaped, not output they never saw |

Principles it applies: 1, 4, 9, 11, 13, 14, 15–18.

## 4. State of the field (not yet searched — confidence noted)
| Level | Claim | Confidence |
|---|---|---|
| Established | Model-driven engineering and code generation from specs (e.g. OpenAPI generators, iPaaS templates) exist and work for repeatable patterns | High (general knowledge, not re-checked) |
| Emerging | AI spec-driven development (Kiro, Spec Kit): spec first, then generate | High (checked earlier, Nov 2026) |
| Our thesis | A layered chain of **uniform handovers with named owners per level**, with AI confined inside levels, keeps generation deterministic and traceable for integration delivery | Low on novelty: **no search done yet** |

Position: extend model-driven and spec-first practice; don't claim it's new until searched.

## 5. Challenges to test (Claude's pushback)
1. **Not everything is deterministic.** Business rules, mapping semantics and exception handling are where the hidden 2% lives. The chain doesn't remove them. It moves them into the spec, where they're visible and owned. That's a gain, but the story shouldn't oversell "fully deterministic".
2. **The spec can become the new wall of text.** Uniform specs need the decision budget (P18) and progressive disclosure (P6), or the problem simply moves up one level.
3. **Rigidity.** A non-standard case needs an escape route (a custom block with an owner and a test), or teams will bypass the chain.
4. **Tooling cost and adoption.** Uniform formats across actors, and across iPaaS products, are a build and governance effort. Who owns the spec schemas?
5. **Where AI still adds value:** drafting specs from intent, checking completeness, suggesting edge cases (exceptions first), explaining diffs. AI doesn't do the final generation.

## 6. Links to sub-projects (to verify, status to confirm)
- **Agentic Integration Builder:** its Oct 2026 design already splits *spec planning* (skill) from *deterministic package building* (code). It's a candidate proof for L2 → L3. Status: prototype? (to confirm)
- **Integration Suite Assisted Development Studio:** source of balance principles 15–19. A candidate home for L1/L2 tooling. Status: to confirm.
- **Integration Registry:** a likely store for specs, owners and traces across levels (thesis).

## 7. For the story
- Possible next rewind beat: a "spec relay", where each person passes a clean, uniform card to the next level and the machine at the end only assembles. The red flaw gets caught as a gap in a card, not in a pile of pages.
- Line to test: *"Generate from what people shaped, not from what they hoped."*
- Possible "before" beat: a 40-page spec lands on two desks, one in a legacy team and one in an AI team. Both readers' eyes glaze over at page 3. Same effect.
- Rewind beat: the people click through a few visual decision cards; the long text flows only between the machines.
- Line to test: *"Pictures for people, paragraphs for machines."*
