# Human–AI control: the base concept (handover v1.3, 2026-11-28)

## 1. Purpose of this project
- Show sponsors and stakeholders how the separate integration projects form **one ecosystem** for governance, architecture design and development.
- Define the **human–AI working principles first**. Component design comes after.
- Serve as the reference model for designing the apps in all the other projects.
- Integration Registry as the likely hub: **thesis, to be tested**.

## 2. Core thesis (ours)
- When AI generates everything from a line of intent, humans can't keep up. Reviewing at the end is not realistic.
- A human-in-the-loop who only approves becomes a **scapegoat**: accountable, but without control.
- Organisations cut headcount (8 → 3), so each remaining person faces more output to review.
- Using AI to summarise AI output closes the loop, but nobody knows what was generated or what was dropped.
- **Humans must be in the flow from inception**, shaping each step, not catching up afterwards.
- **Not "the old way was better":** we want balance — fewer people can work, if their shaping is few, early, short, critical decisions (see principles 15–19).
- First draft of a fundamental answer for integration work: see `02-deterministic-delivery-draft.md`.

**Closing line:** *If you didn't shape it, you can't own it.* / Rewind: *If you shaped it, you can own it.*

## 3. Key terms
| Term | Meaning |
|---|---|
| Accountability without control | The human signs off on work they never shaped |
| Review debt | Fewer people × more AI output = a review backlog nobody can clear |
| Lossy round trip | 2 lines of intent → thousands of lines → a 2-line summary |
| Hidden 2% | Edge cases that start out as decisions nobody made (on expansion) and get dropped as atypical (on compression) |
| Orphaned decisions | AI assumptions that no human owns |
| Spec fatigue | Long, well-written text, human- or AI-made, that nobody reads carefully; same effect in the legacy and the AI world |
| Two channels | Visual, guided decisions for people; long text or structured data for machines and handovers between tools |

## 4. Draft working principles (to refine)
**Control**
1. The human owns intent and decisions; the AI drafts and analyses (decision-rights matrix).
2. Autonomy levels are set per action: Inform → Suggest → Act with approval → Act and report → Autonomous, based on reversibility and blast radius.
3. Undo before speed: sandbox, versioning, nothing irreversible without a human.

**Handovers**
4. Fixed handover contract: what was done, what changed, confidence, what is needed from the human.
5. Meaningful checkpoints: fewer and higher-value, to avoid approval fatigue.

**Information load**
6. Progressive disclosure: summary → diff → detail.
7. Role-based views for governance, architect and developer.

**Trust and the hidden 2%**
8. Calibrated confidence: the AI flags uncertainty and when a task is beyond its depth.
9. Traceability: the why, the sources and the approver for every decision.
10. Skill retention: no deskilling into approvers.
11. **Decisions, not content:** the AI reports what it decided or assumed, not what it wrote.
12. **Exceptions first:** summaries lead with what's unusual, unhandled or uncertain.
13. **Named owners:** a human owner for each edge-case category, set before generation.
14. **Executable intent:** edge cases become tests that humans define.

**Balance (added v1.1, from the Integration Suite Assisted Development Studio board, T51)**
15. **Shape early, decide short:** the tool drives the human decision step by step, at the critical points, while it still matters, never as a late wall of content.
16. **Flow is not blocked:** generation keeps running ahead on safe defaults; a human decision changes only what depends on it, and only what can't be undone waits for the human.
17. **Decision tiers:** critical (must decide, blocks the next irreversible step) · notable (shown, default applies unless changed) · routine (done and logged, visible on demand).
18. **Decision budget:** each checkpoint shows only a few decision cards (target 3–5); everything else sits one click deeper.
19. **Fatigue is measured:** time to decision, approvals made too fast to have been read, override rate and rework rate show whether the balance holds; thresholds are tuned from them.

**Guidance (candidate, added v1.3 from review 2026-11-28)**
20. **Reasoned challenge:** the tools act as a critical friend to architects, business and developers. At decision points they raise short, reasoned pushback: a gap, a risk, an alternative, the limits of an idea. The person can accept it or dismiss it with a reason, and either way it's logged (P9). It counts against the decision budget (P18), so it never becomes nagging.

The tension, in one line: *more human shaping must not mean slower generation or more steps to click through.* Balance = few, early, short, critical decisions + fast generation around them.

### Working notes from review (2026-11-28) — exploring, not concluded
- **Speed answer (Suddha's pick):** "slower start, faster finish". Our thesis, low confidence until measured (principle 19 metrics). Principles 15–19 are the first answer to how.
- **Number of checkpoints / "more approvals?":** deliberately left open; keep exploring.
- **Edge-case ownership is layered and shared (Suddha):**
  - High-level design spec → business + architect own it.
  - Implementation design and code → designer / developer own it.
  - Two kinds of hidden 2%: **overlooked business cases** and **code/design loopholes**.
- **Delivery vs operations (Suddha):** with fully generated delivery, ops has no clear knowledge of where a problem may sit or where to fix it. Ops can benefit from AI summaries, but **this project's focus is the delivery phase**. Delivery-time ownership and traceability (P9) give ops something to work from later.

Open questions: Who sets the autonomy levels (needs a policy layer)? How many checkpoints, and which merge? How should the film show balance (few critical decisions, flow not blocked)?

## 5. State of the field (honest framing)
| Level | Claim | Confidence |
|---|---|---|
| Established | Rubber-stamping, reviewer fatigue and automation bias in HITL are widely recognised | High: several 2026 sources (TechTarget, SiliconANGLE, Omdia, HackerNoon) |
| Emerging | Spec-driven development (audit intent before code; e.g. Kiro, Spec Kit), risk-tiered oversight, verification over line-by-line review, AI auditors for triage | High |
| Known limits | Specs can become walls of text; AI checking AI is still lossy; tests miss what was never specified | High |
| Our thesis | Nobody yet owns the hidden 2% end to end; humans co-shaping decisions with named edge-case ownership fills the gap | Medium: quick search, not an exhaustive review |

Position: **extend** spec-first and risk tiers; don't claim to replace them.

## 6. Story / film: "The Approver" — still exploring the storytelling style
- **Classic** (artifact "The Approver (classic)", local `02 Story/the-approver-classic.html`): playful cartoon, 7 scenes + first rewind (Intent → Decisions → Tests → Build → Handover), live counters generated / approved / understood. Kept for reference, not developed further.
- **v2 flat editorial** (artifact "The Approver", local `02 Story/the-approver-v2-flat-editorial.html`): humans drawn as people; cast Alex (architect, the approver), Sam (developer), Maya (business). Rewind shows layered ownership: Layer 1 high-level design (Maya: credit note without invoice; Alex: async with retry) → Layer 2 implementation (Sam owns "retry can post twice", turns it into a test) → "who owns what" board, handover card (field names only), human gate. MP4-ready (frames computed from time alone). Style not final.
- Beats: 1 Before · 2 The upgrade · 3 The conveyor · 4 The shortcut · 5 The incident · 6 Lossy round trip · 7 What the field says · 8 The rewind.

Two output modes planned: corporate (sponsor/IT leadership deck, risk lens) and playful (animations, short videos, HTML).

## 7. Next steps
1. Keep exploring the storytelling (style, attention, balance message); rewind to reflect principles 15–19.
2. Develop `02-deterministic-delivery-draft.md` as the first fundamental answer.
3. Refine the working principles into a reusable charter and checklist for every app.
4. Map each sub-project onto the principles and the ecosystem (Registry as hub), with status: exists / prototype / concept.
5. Sponsor deck using the same story beats.
6. Optional deeper research pass on the "ownership gap", "slower start, faster finish" and deterministic-chain claims.
