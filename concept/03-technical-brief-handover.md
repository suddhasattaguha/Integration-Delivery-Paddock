# Handover: technical brief (v0.3, 2026-11-29)

Status: **concept** · Owner: Suddha · Next chat starts here

## Decided (Suddha)
- We are not inventing anything. We are balancing established concepts (visual modelling, spec-first, model-driven generation) with AI-assisted delivery.
- The **Integration Registry** is the central repo: it stores and versions the technical brief and exports it as a uniform spec.
- Input to the Registry comes from a guided, visual **capture tool** (Pattern Bench-like). Whether the Registry also edits briefs: **open**.
- The input is a **technical brief**: more specific than intent, less than a step-by-step technical spec. Format: JSON-like or md; UML maybe. Keep validating what fits best.
- **Design leads, app follows:** the current Registry app details are not specs. The Registry app will be built in parallel, based on the design worked out here.
- Adapters are **not necessarily** fixed as either decided in the brief or derived at build.

```
Capture tool ──▶ Registry ──▶ exported spec ──▶ Studio
(Pattern Bench-like)  central repo, versioned   uniform   build
        ▲
   brief design (this project) drives the Registry build
```

## Possible design marker: three field states (kept 2026-11-29, candidate)
| State | Meaning |
|---|---|
| **Fixed** | A person has a reason and sets it |
| **Proposed** | Tool suggests, person confirms |
| **Open** | Derived at build, then shown and logged |

- First use: adapters. May apply to every brief field (to test).
- Possible Registry record per field: value, state, who set it.
- Analogy: ordering food (insist · accept a suggestion · leave to the kitchen).
- Links to concept/01 principles 9 (traceability) and 17 (decision tiers).
- To test: may an Open field touch something irreversible? (principle 16 says that waits for a human)

## Draft brief fields (to test)
- Systems: source/target + capability (API, events, file, OData)
- Interaction: sync req-resp · async · event (Solace) · batch
- Adapters per side (three states, see above)
- Data: object, volume, frequency
- Special logic: split, enrich, dedupe …
- Error handling: retry, idempotency, alerting
- Open points with owner

Suggested format: JSON core (validatable) + short md notes for the unusual; diagrams generated from the JSON, not drawn by hand.

## Provisional test (2026-11-29)
Real `INT-0042.md` **not tested** (git-ignored, computer not connected). Used the INT-0042 example in the Studio's `templates/specs/Integration_Spec_Template.docx`.

| Field | Fit | Gap |
|---|---|---|
| Systems + capability | partial | IDoc not listed; no auth or owner team |
| Interaction | partial | no trigger, latency, ordering |
| Adapters | conflict | template says not to name them |
| Data | partial | no business key, mapping ref, samples, personal-data flag |
| Special logic | partial | filter, code conversion, upsert, defaults |
| Error handling | partial | technical vs business errors, who is informed, resend window |
| Open points | fits | |

Missing: scope, dependencies and limits, non-functionals, acceptance tests, requirement IDs.

Claude's suggestion (not agreed): the brief references the business spec by ID instead of repeating it.

## Next step
- Run the test on the real **INT-0042** (Studio `spec-inputs/INT-0042.md`). Why: it is the Studio's actual delivery input, so it shows what the exported spec must give the build.
- Define the brief fields here first; the Registry data model follows from them.

## Component status (checked 2026-11-28 from files)
| Tool | Status |
|---|---|
| Pattern Bench | prototype (v2.2, 24 Nov; README stale) |
| Integration Registry | prototype (draft 0.9/0.10, 22 Nov; mostly read-only; README stale) |
| Studio | concept → early build (F1 built; F2–F4 ready; T0 drafting) |
| Registry as hub | thesis |

## Parked
- P21 (settle · drive · check) not yet in concept/01
- Story: pit stop vs photo menu metaphor; split-screen film beat
- Studio D24–D26 only on the board, not in repo
