---
status: accepted
supersedes: ADR-0018
relates to: ADR-0006, ADR-0026, ADR-0030
---

# Polar Affect Model with Descriptor Direction and User Intensity

The 44-day alpha established that a single tap on a cartesian Affect Grid was being asked to encode two independent judgements at once — *which* feeling it is and *how much* of it there is — with no way to express a mismatch between them except by corrupting the coordinate. Journaly replaces cell-based affect capture with a polar model over the circumplex, in which each judgement has its own control and is assigned to whichever party can actually make it.

1. **Bearing → direction.** The angle $\theta$ from Homeostasis identifies *which* feeling. Its canonical value comes from the Emotion Descriptor, not from the user's aim (ADR-0030).
2. **Elevation → intensity.** The radius $r$ from Homeostasis states *how much*. This is supplied by the user and is legitimately subjective: magnitude is the one component only the person feeling it can report.
3. **Blast radius → recall breadth.** A user-controlled tolerance $\rho$ determines how wide a region of affect space is searched, and therefore how many Descriptor Borders the query overlaps. It controls how precisely the feeling is being named, not what is stored.
4. **Aim is a query, not a measurement.** The coordinate the user aims at is retained as the **Approach Coordinate** — a search term, recorded for diagnostic purposes and never used by the attribution engines. The canonical coordinate is the confirmed descriptor's direction at the user's stated intensity.
5. **The Affect Grid is demoted to a navigation device.** It retains no measurement authority. Its resolution affects how quickly a word is found and nothing else, which abolishes the 5×5-versus-7×7 question rather than answering it.
6. **Homeostasis is unreachable by aiming.** At $r = 0$ the angle is undefined, so no descriptor can mean it. Homeostasis becomes a direct one-tap affordance outside the aiming surface — the minimum-range dead zone — which also makes the most common check-in ("fine, nothing to report") the cheapest interaction available.
7. **One coordinate, many labels.** A query may overlap several borders and the user may confirm several descriptors, but exactly one is the **primary**, and only the primary carries coordinate authority. Co-present labels are recorded without coordinates. This preserves ADR-0026's single-coordinate invariance and its vector-cancellation protection, while making ambivalence *detectable* — entries whose co-present labels sit far apart in affect space are the ambivalent ones — rather than assumed away.

## Consequences

- **ADR-0018 is honoured, not reversed.** Its accessibility requirement stands and is better served than before: bearing and intensity are two independent 1D scalar controls, which are the most screen-reader-native widgets available, where a 2D drag gesture is not. Its *measurement* rationale ("precision exceeds self-reporting accuracy") is retired as superseded by this model, not refuted — the alpha confirmed self-report imprecision, but located it in the aim rather than in the scale.
- **ADR-0006 is partially revived.** Continuous aiming returns, and its neutral snap reappears as the minimum-range dead zone, though arrived at from the opposite direction.
- **Intensity cannot be backfilled.** Historical rows receive a null radius; no value is inferred for them.
