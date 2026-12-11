# Handover: user journey through screens (v0.2, 2026-11-29)

Status: **concept** · Owner: Suddha · **Next chat starts here** (replaces the starting point and next step in concept/03)

## Current focus (Suddha)
- Understand, **for a single user**, how the journey happens through **screen transitions**.
- **The user is the developer.** The app is the **developer workbench / AI assistant for code generation in SAP BTP** (Studio). (Corrected v0.2: the architect as first user was Claude's drift, not Suddha's choice.)
- Stay on **high-level app design principles**. No deep dive into one component or field-level design.

## Decided (Suddha)
- This project decides the **contracts**. Where input comes from is left aside; input is designed within each app's own scope.
- **Design leads, app follows:** current Registry app details are not specs. The Registry app is built in parallel from the design here.
- Adapters are not necessarily either decided in the brief or derived at build.
- **Fixed · Proposed · Open** is kept as a possible design marker (candidate, details in concept/03).

## Developer journey sketch (Claude's proposal v0.2, not yet reviewed)
```
1 Pick up      spec arrives (e.g. INT-0042)
      ▼
2 Understand   summary; Proposed/Open items first
      ▼
3 Settle       confirm or fill the few open points ◀─┐
      ▼                                              │ change
4 Generate     build + preview, traced to spec  ─────┘
      ▼
5 Verify       tests, diff, gaps flagged
      ▼
6 Hand over    human gate → deploy, status visible
```
- Details one tap deeper, not extra screens.
- Open items don't block unless hard to undo.
- User can leave and resume.
- Analogy to test: a pit stop (car arrives prepared, crew does a few precise actions).
- Draws on concept/01 principles 4, 6, 12, 15–18.

Dropped: architect-based sketch (v0.1) — wrong user.

## Open questions
- Do these screen steps match the developer journey in the workbench?

## Parked
- INT-0042 test on the real file (only a provisional test on the template example so far, see concept/03)
- Brief fields and format (concept/03)
- Items listed as parked in concept/03

## Way of working
Suddha leads, Claude reflects. Short answers, simple schematics and analogies, one question at a time. Don't introduce a user, role or scope Suddha hasn't named.
