# Problem statement: draft v0.4 (2026-12-11)

Status: **concept** · Owner: Suddha · For us first, not for stakeholders yet.
Rule: no tools (Pattern Bench, Registry, …) until this problem is agreed.

## Context (set 11 Dec)
This is about **integration**: distributed, hybrid, multi-platform. The unit is **decisions, not lines of code**:
platform choice, pattern, sync/async, orchestration, flow logic, retries/idempotency, handovers between systems.
Failures happen *between* systems, where nobody owns the whole flow.

## Nature of integration (dimension added 11 Dec)
- Integration is **largely deterministic**: source, target, data format, patterns, platform capabilities,
  capacities and design principles. Even the "creative" parts follow known rules, not inspiration.
- The risk sits in the **few judgement points**: mapping meaning between systems, exceptions,
  error handling across systems, trade-offs between platforms.
- So the problem is not "AI everywhere is risky". **The few judgement points get buried in generated output, and nobody owns them.**

## Core sentence (locked, Suddha)
Speed is fine. The question is **where control sits, who holds it, and how it's built in from start to end.**

## In one sentence
Agentic delivery makes integration designs and flows fast and cheap to produce,
but nobody decides **who runs them and who answers for them**.
So accountability lands on a few approvers who sign decisions they never made.

## What goes wrong
1. **A means without an end state.** "Agents, speed, lower cost", but who runs it when it's built?
2. **Decisions outrun understanding.** Approval turns into rubber-stamping of designs nobody shaped.
3. **People become pipes.** Document in, flow out, tests pass, but nobody knows *what it was built on*.
   Not new (long specs were skipped before). AI removes the **last moment where someone was forced to understand the design**: building it by hand.
4. **Decisions nobody can recover.** AI can explain *what* a flow does, but not *why* it was decided, unless that decision was made and recorded upstream.
   Operations was already reactive and disconnected before AI. What AI changes is the safety net: the original builders who knew the why.
5. **Knowledge and direction fade.** Over time we lose our understanding of our own landscape: its principles, anchors and vision.
   *Whose vision are we implementing, and who carries it now?* Slow and invisible.
   (Established: Bainbridge's "Ironies of Automation" (1983) and deskilling. Our twist: losing the *direction*, not just the skill.)

6. **Judgement points buried.** The deterministic majority hides the few decisions that need a person. Volume makes them invisible.

## What it is NOT
- Not "AI makes bad integrations". Not "speed is bad".
- Not "ops will get worse". AI may even help ops (more uniform flows, explanations).
- It's **decisions that nobody owns**.

## Pre-mortem: December 2028, the programme failed (Gary Klein's technique)
| View | Headline | Point |
|---|---|---|
| Delivery | "We shipped solutions we can't defend or support." | 2, 4 |
| Sponsor | "We bought speed with no plan for the end state." | 1 |
| Ecosystem | "We built inside out." Small tools, no outside-in vision → disconnected, cost overrun | 1 (also a mirror for our own tools) |
| Knowledge | "We lost our understanding of our own solutions." | 5 |
| Developers | "We shipped flows without knowing what they were built on." | 3 |
| Operations | "We run what we don't understand, and that was true before AI." | 4 |

Caution: most headlines confirm our own lens. Still needed: failure reasons that have nothing to do with control.
Status: foreseeable risk, **not yet observed** in Suddha's landscape. Present it as a pre-mortem, not as evidence.

## End-state pictures: the mirror for sponsors (draft)
| Picture | Who runs the landscape in 2028 | Control |
|---|---|---|
| **A · The Switchboard** | 1–2 people; AI designs, builds, runs and fixes | None in practice. Humans can't steer |
| **B · The Stressed Few** | Small team (architects, senior developers, coordinators) rubber-stamping agent output | On paper only. More stressed than today |
| **C · The Race Team** | **Same headcount as B**; people shape the few critical decisions early, the machine builds fast around them | Real. They can defend what ships |

Key point: B and C can be the same size. The difference is **where control sits**, not how many people you keep, so it doesn't fight the sponsor's cost goal.
A and B are Suddha's; C is Claude's proposal (Suddha agreed it fits). Today, most people haven't pictured any end state. The story should make them pick one.

## Parked: bridge to Picture C (answer side, Suddha not yet sold)
"**Your decisions become the spec.**" Integration is deterministic, so control comes from giving people tools
(built with AI, not necessarily AI) that capture their decisions visually and deterministically. Those decisions
become the technical input to the next step: no long text specs, and nothing to interpret.
Origin: started inside out (Pattern Bench, for assessing versioning impact), then the ecosystem view grew.
Established basis: model-driven design and golden paths. Status: **concept / candidate**.

## How much (to quantify, in decisions and flows)
| Signal | Type |
|---|---|
| Decisions per flow (platform, pattern, error handling, …), and how many have a named owner | Thesis, to measure |
| Flows approved faster than their decisions could be understood | Thesis, to measure |
| Systems/hops per flow (where ownership breaks) | Thesis, to measure |
| Ops load. Suddha's illustration: ~2,000 solutions in production, ~100 new every 6 months, teams changing over the years | Illustration, not measured |
| Incidents in which the "why" had to be found by going back to the original builders | Thesis, to measure |
| Background: review effectiveness drops when volume or speed goes up (SmartBear/Cisco, code). DORA 2024: more AI adoption ↔ less delivery stability | Fact, high (checked 11 Dec), but **code-level, a weak fit for integration**. Integration-specific evidence still needed |

## Why now
Generating designs and flows became cheap. Decision ownership and understanding didn't grow with it, and teams are shrinking.

## Open
- Is the main pain the approver, or the sponsor with no end state?
- Which 2–3 end-state pictures do we offer?
- Integration-specific evidence (search not done yet).
