# Functional Flow And Layout Basis

This document defines the product-level logic used to place and constrain the SolidWorks concept assembly. It is the basis for further layout optimization, not only a part list.

## Product Function

The device is treated as a paper-based sweat/sample diagnostic cartridge. The user interacts with a left inlet actuator, the sample moves through a paper/capillary path, the main biochemical/electrochemical readout happens in the right reaction well, and excess liquid or a liquid-front indicator continues into a downstream progress/readout strip.

## User Operation Flow

1. The user applies sweat/sample or reagent at the left inlet area.
2. `02` is pressed, twisted, or seated into the left socket of `01`.
3. The lower barrel/lip of `02` engages the inlet socket and collection paper pad `10`.
4. Liquid is taken up by `10` and pulled through capillary channel `11`.
5. Liquid reaches the right reaction well `03` and reaction paper/electrode stack `12` / `04` / `15`.
6. Downstream flow continues into wick/progress module `13`.
7. `06` shows visible liquid-front progress, timing, or volume progression along the downstream direction.
8. `07` provides electronic/FPCB contact access for the electrode readout.
9. `05`, `08`, and `09` represent an open lid/hinge mechanism over the reaction well.

## Module Roles And Layout Rules

### 01 Base

Role: fixed carrier, flow-path substrate, and reference frame for all modules.

Position rule: it defines the top working plane. All paper, electrode, well, inlet, wick, and progress modules must relate to this top plane.

Required relationships:
- left inlet socket aligns with `02` and `10`
- right reaction socket aligns with `03`, `04`, `12`, and `15`
- shallow groove should visibly connect inlet -> channel -> reaction -> downstream wick/progress area

### 02 Cap-Plunger / Inlet Actuator

Role: user-operated inlet cap/plunger. It is not a gear. It represents the cropped reference component with faceted upper cap, smooth lower barrel, side window/notch, and bottom lip.

Position rule: the bottom seating face/lip sits at the `01` left socket/top area; the barrel and faceted cap remain above the base.

Required relationships:
- concentric with the left base socket
- bottom seating face located at the base top/socket area
- should not interfere with the progress strip
- future push behavior can be represented by replacing the seating mate with a limit-distance mate

### 10 Collection Paper Pad

Role: first fluid receiving paper pad under/near the left inlet.

Position rule: centered under `02` and concentric with the left inlet socket.

Required relationships:
- concentric with `01` left socket and `02`
- top/bottom face aligned to the paper working plane
- connects directly to `11`

### 11 Capillary Channel

Role: paper/capillary transport strip from collection pad to reaction well.

Position rule: spans left inlet region to right reaction region, on the base top/paper plane.

Required relationships:
- upstream end overlaps `10`
- downstream end overlaps/enters the reaction well stack
- should be visually supported by the shallow groove in `01`

### 03 Reaction Well Insert

Role: physical reaction chamber or well frame.

Position rule: seated in the right circular socket of `01`.

Required relationships:
- concentric with right base socket
- contains/alignment reference for `04`, `12`, and `15`
- must remain clear of `06` and `13` except at intentional downstream outlet

### 04 Sensor Electrode Patch

Role: electrochemical electrode pad inside the reaction well.

Position rule: centered inside `03`, on the reaction/paper plane.

Required relationships:
- concentric with `03`
- accessible to `07` by implied conductive/FPCB connection

### 12 Reaction Paper Disc

Role: biochemical reaction paper carrying GLU/CRE/UA zones plus reference/counter zones.

Position rule: centered in `03`, aligned with `04`.

Required relationships:
- concentric with `03` and `04`
- hydraulically downstream of `11`

### 15 Reaction Gasket Ring

Role: sealing and liquid confinement around the reaction paper/electrode stack.

Position rule: concentric with `03` and `12`.

Required relationships:
- keeps reaction liquid inside well region
- should not cover electrode/detection zones completely

### 13 Evaporation Wick / Downstream Tail

Role: downstream paper wick that pulls liquid beyond the reaction zone and feeds or correlates with the progress indicator.

Position rule: placed after the reaction well, directed toward `06`.

Required relationships:
- upstream end close to reaction well outlet
- downstream end points toward the beginning of `06`
- should not cross over `02`
- should not overlap the central electrode pads except through intended outlet

### 06 Progress / Liquid-Front Readout Strip

Role: visible downstream liquid-front/progress indicator, similar to a lateral-flow progress window or timing/volume guide.

Position rule: flat on the base top surface, downstream of the reaction/wick path. Its baseline direction must match liquid travel from `13`, so the scale has a functional reading direction.

Required relationships:
- fixed horizontal pose to avoid SolidWorks mate flipping
- positioned near the front/right downstream region
- tick baseline points from reaction/wick outlet toward the device edge
- must not overlap `02`, `03`, or `07`
- no coincident face mate is used because it previously flipped upright

### 07 FPCB Contacts

Role: electrical interface pads/traces.

Position rule: front edge region, away from the progress strip enough to remain readable and manufacturable.

Required relationships:
- on top plane/front edge
- functionally connected to `04`, but not physically blocking the liquid progress strip

### 05 / 08 / 09 Lid And Hinge

Role: open lid concept over reaction well.

Position rule: behind/above the right reaction well.

Required relationships:
- `08` is the hinge support
- `09` is the visual hinge pin
- `05` is currently a movable open-state lid, not yet a true constrained hinge mechanism

## Final Layout State

Validated final positions from assembly analysis:

- `02`: approximately `(-24, 3, -6) mm`, seated at the left inlet.
- `03`: approximately `(24, 0, -12) mm`, right reaction well.
- `11`: approximately `(0, 3, -9) mm`, inlet-to-reaction capillary bridge.
- `13`: approximately `(31, 3, 2) mm`, oblique downstream wick.
- `06`: approximately `(37, 3, 7) mm`, fixed flat downstream progress window centered over the downstream half of `13`.
- `07`: approximately `(12, 3, 22.95) mm`, front electrical/FPCB interface.

Functional flow after optimization:

`02/10 inlet -> 11 channel -> 03/12/04/15 reaction stack -> 13 wick -> 06 progress strip`

The estimated `13` wick path is `(19.2, -7.2) mm -> (42.8, 11.2) mm`. The estimated `06` progress window path is `(30.9, 2.2) mm -> (43.1, 11.8) mm`. This means `06` overlays the downstream half of `13` instead of drifting away as a detached scale.

## Current Optimization Target

The next layout optimization should prioritize:

1. Making the internal path visible through an exploded or section configuration.
2. Turning the `02` seating relation into a limit-distance plunger relation if push travel is required.
3. Replacing the visual hinge with a true knuckle/pin mate if lid motion is required.
4. Replacing the raised side-window marker on `02` with a real cut if a robust tangent cut workflow is available.
