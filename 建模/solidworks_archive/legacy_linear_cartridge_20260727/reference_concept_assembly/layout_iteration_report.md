# Layout Iteration Report

## Objective

Rebuild the assembly from a user-flow perspective rather than treating each part as an isolated visual object. The final layout should support this functional sequence:

`02 inlet actuator -> 10 collection paper -> 11 capillary channel -> 03/12/04/15 reaction stack -> 13 downstream wick -> 06 progress readout -> 07 electrical interface`

## Problems Found

1. `02` was previously too tall and wrongly mated, causing the barrel to hang below `01`.
2. `06` was initially a decorative oblique scale, not functionally aligned with the downstream fluid path.
3. A coincident face mate flipped `06` upright beside `02`.
4. After fixing the flip, `06` was still horizontally fixed but floating too high above `01`.
5. The downstream wick `13`, progress strip `06`, and contacts `07` competed for the same front/right area.

## Iterations

### Iteration 1

- Added a functional flow document.
- Reinterpreted `06` as downstream liquid-front/progress readout.
- Rebuilt `06` with its local geometry aligned to a 38-degree downstream path.
- Rebuilt `13` as a matching oblique wick/tail.
- Updated `01` shallow grooves to represent inlet-to-reaction and reaction-to-downstream flow.

Result: flow direction became logical, but `06` started too close to `03`.

### Iteration 2

- Shifted `06` farther to the front/right downstream region.
- Shortened `06` so its start is outside the reaction chamber footprint.
- Moved `07` contacts to the front-left/center region to avoid fighting with the progress strip.

Result: functional placement improved, but fixed `06` height was slightly wrong.

### Iteration 3

- Adjusted `06` insertion height so it sits on the top surface of `01` rather than floating or embedding.
- Kept `06` fixed rather than face-mated to avoid SolidWorks flipping.

Result: final validated data shows `06` flat, fixed, on the top plane, and downstream of `13`.

## Final Validated State

Component count: `15`

Mate count: `17`

Key component positions from assembly analysis:

| Component | Position XYZ mm | Fixed | Interpretation |
|---|---:|---|---|
| `02_plunger_knurled_draggable-1` | `(-24.0, 3.0, -6.0)` | No | inlet actuator seated on left socket |
| `03_reaction_well_insert-1` | `(24.0, 0.0, -12.0)` | No | reaction chamber centered on right socket |
| `06_oblique_ruler_strip-1` | `(37.0, 3.0, 7.0)` | Yes | downstream progress window centered over `13` |
| `07_front_fpcb_contacts-1` | `(12.0, 3.0, 22.95)` | No | front electrical interface, separated from `06` |
| `13_internal_evaporation_wick_tail-1` | `(31.0, 3.0, 2.0)` | No | wick from reaction outlet toward `06` |

Estimated top-view flow endpoints:

- `13` wick: `(19.2, -7.2) mm -> (42.8, 11.2) mm`
- `06` progress window: `(30.9, 2.2) mm -> (43.1, 11.8) mm`
- `06` now overlays the downstream half of `13`, so it reads the wick/progress path instead of drifting to the right as a detached scale.

## Final Design Logic

- `02` is the user-operated inlet actuator.
- `10` receives fluid under/near `02`.
- `11` bridges the left inlet to the right reaction well.
- `03`, `04`, `12`, and `15` form the reaction/electrochemical stack.
- `13` pulls liquid out of the reaction area and points toward the progress readout.
- `06` is no longer a decorative ruler. Its angled baseline follows the downstream wick direction, so the tick marks can plausibly indicate liquid-front progress or timing.
- `07` is kept at the front as the electronic/FPCB interface and is separated from the progress strip.

## Remaining Engineering Limits

- `02` side window is represented as a raised frame, not a true cut through the barrel.
- `05/08/09` are still a visual hinge concept, not a fully constrained hinge mechanism.
- `06` is fixed rather than mated because the available face mate caused orientation flipping. This is acceptable for layout review but could later be replaced by a stable reference-plane mate.
- Drawing view generation through the current REST layer failed for assembly standard views; assembly transform analysis was used for verification instead.
