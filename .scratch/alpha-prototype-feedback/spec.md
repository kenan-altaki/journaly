# Spec: Prototype 2 — Affect Grid Resolution and Per-Cell Granularity Variants

## Overview
Prototype 2 investigates whether extending the discrete 5×5 Affect Grid ([ADR-0018](file:///home/kenan/Documents/MTI/journaly/docs/adr/0018-discrete-5x5-affect-grid-as-universal-default.md)) to 7×5 or 7×7—and refining descriptor selection to discrete per-cell palettes—eliminates emotional over/under-reporting while maintaining mobile touch accessibility and sub-5-second check-in latency.

Built as a multi-variant UI prototype per [UI.md](file:///home/kenan/Documents/MTI/journaly/.agents/skills/prototype/UI.md) hosted directly on the existing FastAPI alpha runner.

## Core Variants

### Variant A: 5×5 Grid with 25 Per-Cell Descriptor Palettes
- **Grid Structure**: 5 rows (Energy) $\times$ 5 columns (Valence) $\in \{-1.0, -0.5, 0.0, 0.5, 1.0\}^2$.
- **Touch Target**: $\approx 64\text{px} \times 64\text{px}$ (optimal accessibility).
- **Granularity**: Each of the 25 cells has its own curated set of 2–3 precise adjectives (e.g., $(-0.5, -0.5) \to$ *Weary*, *Disheartened*, *Uneasy*).

### Variant B: 7×5 Grid (High Valence Sensitivity)
- **Grid Structure**: 5 rows (Energy) $\times$ 7 columns (Valence) $\in \{-1.0, -0.67, -0.33, 0.0, 0.33, 0.67, 1.0\} \times \{-1.0, -0.5, 0.0, 0.5, 1.0\}$.
- **Touch Target**: $\approx 46\text{px}$ width.
- **Granularity**: 35 discrete cells, testing whether users can reliably discern 7 discrete steps of valence without hesitation.

### Variant C: 7×7 Grid (Symmetric High-Resolution)
- **Grid Structure**: 7 rows $\times$ 7 columns $\in \{-1.0, -0.67, -0.33, 0.0, 0.33, 0.67, 1.0\}^2$.
- **Touch Target**: $\approx 44\text{px} \times 44\text{px}$ (minimum mobile tap boundary).
- **Granularity**: 49 discrete cells with tightly focused descriptors to evaluate whether high resolution causes decision paralysis or enhances emotional self-insight.

## Floating Variant Switcher ([UI.md](file:///home/kenan/Documents/MTI/journaly/.agents/skills/prototype/UI.md))
- Fixed pill bar pinned to bottom-center of viewport.
- Controls: `←` / `→` arrow buttons, clickable variant labels (`A: 5×5 (25 Palettes)`, `B: 7×5 (35 Cells)`, `C: 7×7 (49 Cells)`).
- Keyboard shortcuts: Arrow keys `Left` / `Right` cycle variants when no input is focused.
- State: Persisted in URL query string `?variant=A|B|C` for reload stability and mobile bookmarking.

## Interaction Mechanics
1. **Single-Tap Coordinate Selection**: Tapping a cell highlights the cell and reveals its 2–3 dedicated adjectives in an inline drawer/sheet.
2. **Instant Fast-Log**: Tapping an adjective selects it and confirms the entry immediately.
3. **Bare Coordinate Log**: A direct "Log (v, e)" button allows completing the check-in without selecting any descriptor word.
4. **Context Factor Section**: Retains current 15 factors until research in [02-research-context-factor-grouping.md](02-research-context-factor-grouping.md) completes.

## Git & Execution Strategy
- **Branch**: `prototype/ui-granularity-variants` branched from `prototype/fastapi-alpha-runner`.
- **Primary Source Preservation**: Retained as a throwaway branch out of `master` per Rule 6 of [prototype](file:///home/kenan/Documents/MTI/journaly/.agents/skills/prototype/SKILL.md).
