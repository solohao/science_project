# Component Relationship and Design Log

Assembly: `reference_concept_draggable_assembly.SLDASM`

This document records the functional interpretation, current constraints, issues found during review, and model decisions. Update it whenever the CAD model is optimized.

## System-Level Interpretation

The reference image is treated as a compact paper-based diagnostic cartridge. The external plastic-like carrier holds a paper microfluidic/electrochemical sensing stack. The literature background suggests these functional modules:

- Collection zone: receives sweat/sample.
- Capillary transport zone: paper channel carries liquid by spontaneous capillary flow.
- Reaction/sensing zone: electrochemical detection region; in the DN paper this maps to GLU, CRE, and UA working electrodes plus reference/counter electrodes.
- Evaporation/wicking zone: helps maintain flow and prevents stagnation.
- Optional iontophoresis module: hydrogel pads induce sweat at rest.
- Electronic interface: FPCB/contact region for signal readout.

## Component Roles and Current Relationships

### 01_base_fixed.SLDPRT

Role: fixed outer carrier/body. It provides the rounded rectangular device base, left inlet/socket, right reaction well recess, and front electronics window.

Current constraints: fixed in the assembly.

Confirmed fix: a shallow internal groove has been cut into the base top surface. The main groove connects the left collection socket toward the reaction well, and a branch leads toward the progress/wick region. This makes the liquid path physically legible instead of relying only on a floating paper strip.

### 02_plunger_knurled_draggable.SLDPRT

Role: bottle-cap-like reagent/sample inlet cap or plunger above the left inlet. The dedicated crop `02.png` shows this is not a gear and not a normal screw. It is a multi-feature operating component composed of a top cap, a faceted cap skirt, a cylindrical barrel below the cap, a side rectangular notch/window, and a bottom sealing/retaining lip.

Image-based interpretation from `02.png`:

- Top: flat circular press/turn surface.
- Upper side: regular faceted skirt, similar to a bottle cap or reagent vial cap edge. The facets are broad rectangular panels, not individual protruding gear teeth.
- Middle: smooth cylindrical barrel extending downward from the cap. This barrel is larger and more visible than the simple insertion post in the current model.
- Side detail: a rectangular vertical cut/notch/window on the barrel side. This could be a viewing window, locking slot, vent, release slot, or bayonet engagement feature.
- Bottom: a thin circular flange/lip/gasket ring around the barrel base. This likely seals against or locates into the lower socket.
- Below the component: the base has a circular receiving recess with cutout partitions, suggesting `02` interacts with an internal valve/lock/flow-control part rather than being only a decorative cover.

Functional hypothesis: `02` is best treated as a cap-plunger/rotary actuator for sample or reagent handling. It may be pushed or rotated to open a flow path, release stored reagent, pierce a membrane, or press liquid into the paper channel. The polygon cap provides grip; the barrel fits the socket; the lower lip seals/locates; the side notch may align with a fixed feature to indicate or control open/closed position.

Current geometry: compact multi-step cap-plunger, revised after the 01/02 side-view mismatch. It has an 11 mm smooth lower barrel, a thin bottom sealing/retaining lip, a regular 20-sided faceted cap skirt, a round top land with a shallow ring/inset detail, and a side rectangular window/notch represented as a raised frame on the barrel side. Total local height is now about 16.6 mm rather than the previous oversized 28.9 mm.

Current constraints: concentric with the left socket in `01_base_fixed`; the current bottom seating face is coincident with the base top/socket area. This keeps the barrel and cap above `01` instead of hanging below it.

Resolved: the model now includes a visible smooth barrel, bottom lip/flange, and side rectangular window/notch feature. The height relationship was also corrected: the earlier model accidentally mated an upper face near the base top, burying the barrel below `01`; the current assembly mates the lower seating face instead. Remaining limitation: the side window is represented as a raised frame rather than a true tangent-plane cut, because the current REST interface does not expose a robust tangent-plane side cut workflow.

Future refinement: rebuild `02` as a multi-step cap-plunger: faceted top cap, smooth lower barrel, side slot/window, bottom sealing lip, and optional limit-distance/rotation freedom. If it is simply a removable cap, the seated mate is appropriate. If it is an actuator, replace the seated coincident mate with a limit-distance or rotation-capable mate.

### 03_reaction_well_insert.SLDPRT

Role: annular reaction well wall/insert at the right side. It defines the detection chamber boundary.

Current constraints: concentric with the base reaction socket and coincident with the base reaction recess.

Design note: this should remain mostly fixed relative to the base. Later, it may be merged conceptually with the base if the cartridge is a molded one-piece shell.

### 04_sensor_electrode_patch.SLDPRT

Role: visible five-electrode sensing patch: three biomarker working electrodes plus reference/counter electrodes.

Current constraints: concentric with reaction well and coincident to the base top face.

Design note: this is an external/visible simplified sensor patch. Internally, `12_internal_reaction_paper_disc_GLU_CRE_UA` is the paper-electrochemical layer that better represents the paper-based sensor array.

### 05_lid_ring_open_draggable.SLDPRT

Role: opened cover/lid ring above the right reaction well. It now includes hinge ears.

Current constraints: intentionally floating to allow manual dragging in SolidWorks.

Design note: it is currently a visual open-lid state, not a true hinge mechanism. A true mechanism would require cylindrical hinge knuckles or holes and a concentric mate to the hinge pin.

### 06_oblique_ruler_strip.SLDPRT

Role: progress/readout strip similar to a lateral-flow or visible progress indicator. The reference image shows tick marks aligned along one baseline, likely indicating liquid-front progress, timing, or volume progression rather than electronic measurement scale.

Confirmed fix: the strip has been rebuilt as a front/right downstream progress-window component. It is no longer a decorative ruler. Its tick-head baseline remains aligned and is angled along the downstream flow direction from the reaction/wick outlet toward the front/right device edge.

Second fix after side-view review: the strip is now inserted fixed in a horizontal top-surface pose. The earlier coincident mate to the base top face was removed because SolidWorks solved it by flipping the strip upright beside `02`.

Final optimization: the strip was moved to approximately `(x=39 mm, y=3 mm, z=10 mm)` and shortened so its estimated upstream end is about 16.5 mm from the reaction well center. This keeps it downstream of the reaction chamber instead of overlapping `03`. It is aligned with `13_internal_evaporation_wick_tail`.

Current constraints: fixed horizontal placement on the base display region; no face mate is applied to `06`.

Design decision: the progress strip is a liquid-front/timing/volume readout for downstream paper flow. It should visually continue from `13`, not route through the reaction chamber and not compete with the FPCB contact pads.

### 07_front_fpcb_contacts.SLDPRT

Role: front electronic/FPCB contact traces.

Current constraints: coincident with base top face. Final placement is shifted toward the front-left/center region, approximately `(x=12 mm, z=22.95 mm)`, to avoid overlap/confusion with the downstream progress strip.

Design note: acceptable as a simple interface; later can be connected visually to the reaction electrodes by thin conductive traces. It should remain visually distinct from `06`, because `07` is electrical and `06` is fluid-progress/readout.

### 08_hinge_base_bracket_fixed.SLDPRT and 09_hinge_pin_fixed.SLDPRT

Role: visual hinge support and hinge axis for the opened lid.

Current constraints: hinge base is coincident to base top face; hinge pin is fixed as a visual axis.

Design note: current hinge is visual. To make it mechanically meaningful, add lid hinge knuckles/holes and mate them concentrically to the hinge pin.

## Internal Modules

### 10_internal_sweat_collection_paper_pad.SLDPRT

Role: paper collection pad under the left plunger/inlet.

Current constraints: bottom face coincident with the base top face; concentric with left inlet/socket.

Design note: good functional location. It should connect to the capillary channel and not be hidden completely by the plunger in review views.

### 11_internal_capillary_channel.SLDPRT

Role: paper capillary bridge carrying liquid from collection pad toward reaction well.

Current constraints: coincident with base top plane.

Design issue: a paper strip alone is not enough to express internal routing if it is hidden or looks like a surface decal. The base should also include a shallow groove/trench that indicates the physical path for liquid.

### 12_internal_reaction_paper_disc_GLU_CRE_UA.SLDPRT

Role: internal reaction disc with three biomarker zones (GLU, CRE, UA) and smaller reference/counter pads.

Current constraints: coincident with base top plane and concentric with reaction well.

Design note: should remain centered in the reaction well. Later, labels or color/material can distinguish GLU/CRE/UA if appearance control becomes available.

### 13_internal_evaporation_wick_tail.SLDPRT

Role: evaporation/wicking tail, representing the paper evaporation zone that keeps flow moving after the reaction zone.

Current constraints: coincident with base top plane. Final placement is approximately `(x=31 mm, z=2 mm)` with a 38-degree path direction. Its estimated endpoints are `(19.2, -7.2) mm -> (42.8, 11.2) mm`, so it starts from the reaction outlet region and points into the `06` progress/readout strip.

Design note: this is the physical downstream paper path that gives `06` a functional reason to exist. `06` should read the progress of liquid moving along or adjacent to this wick.

### 14_internal_iontophoresis_hydrogel_pair.SLDPRT

Role: paired hydrogel pads inspired by the IPP paper's iontophoresis module for sweat induction at rest.

Current constraints: coincident with base top plane.

Design note: optional for the reference image, but justified by the paper background. If the concept is meant to be a standalone cartridge rather than skin patch, this module may be de-emphasized or hidden.

### 15_internal_reaction_gasket_ring.SLDPRT

Role: thin spacer/sealing ring around the reaction zone.

Current constraints: coincident with base top plane and concentric with the reaction well.

Design note: useful for explaining sealing/spacing around the reaction disc.

## Immediate Fixes Identified

1. Done: `02_plunger_knurled_draggable` is now seated to `01_base_fixed` using the lower seating face, not an upper cap face. This corrects the 01/02 height relationship.
2. Done: `06_oblique_ruler_strip` was rebuilt, flattened, shortened, and shifted into the downstream front/right progress/readout region. It now follows the wick direction instead of acting as a random surface scale.
3. Done: `13_internal_evaporation_wick_tail` was rebuilt as an oblique downstream wick that points from the reaction outlet toward `06`.
4. Done: `07_front_fpcb_contacts` was shifted away from `06` so electrical and fluid-progress functions occupy distinct regions.
5. Done: `01_base_fixed` now has a shallow physical liquid groove/channel connecting left collection area to right reaction well and toward the wicking/progress region.
6. Next: refine the groove cross-section and paper channel stack so the internal path is visible in an exploded/section view.
7. Next: decide whether `02` is a removable cap or pushable plunger; add limit-distance mate only if push travel is needed.
