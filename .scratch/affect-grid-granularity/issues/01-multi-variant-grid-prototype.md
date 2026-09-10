# Issue 01: Multi-Variant Affect Grid UI Prototype (5×5 vs. 7×5 vs. 7×7)

Status: ready-for-agent
Type: prototype
Author: Kenan
Date: 2026-09-10
Blocked by: 

## Objective
Implement Prototype 2 on branch `prototype/ui-granularity-variants` off `prototype/fastapi-alpha-runner` to empirically compare three Affect Grid granularities with per-cell Emotion Descriptor palettes:
1. **Variant 5×5**: Discrete 5×5 matrix with 25 per-cell descriptor palettes (2–3 adjectives each) and instant fast-log.
2. **Variant 7×5**: Valence-stretched matrix (7 valence steps $\times$ 5 energy steps) testing subtle emotional distinctions.
3. **Variant 7×7**: High-resolution 49-cell matrix testing cognitive boundary precision against tap ergonomics.

## Requirements
- Floating variant switcher allowing seamless switching between 5×5, 7×5, and 7×7 in the active web runner.
- Immediate fast-log on adjective tap or bare coordinate log via primary button.
- Measure interaction completion time and tap targeting precision across desktop and mobile viewports.

## Comments
- Spun out from `.scratch/alpha-prototype-feedback/issues/01-raw-ux-feedback.md` decisions.
