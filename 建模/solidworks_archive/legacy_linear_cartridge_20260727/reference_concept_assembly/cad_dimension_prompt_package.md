# CAD Dimension Drawing Prompt Package

This document is for generating engineering-style dimension and position-reference images for SolidWorks reconstruction. The target is not a beautiful concept render. The target is a consistent set of CAD-like drawings that define dimensions, positions, layer heights, alignment constraints, and assembly relationships.

Use this together with the previously generated concept-view package and the final concept images in `D:\Downloads\concept_views_final`.

## 1. Current Reference Images

### Strong References To Use

Use these images as primary references because their functional relationships are mostly correct:

- `D:\Downloads\concept_views_final\image_10_functional_flow.png`
  - Best reference for system functional topology.
  - Shows fluid path, electrical path, `05/06/16` distinction, and `06` over downstream `13`.

- `D:\Downloads\concept_views_final\image_05_exploded.png`
  - Best reference for exploded layer stack.
  - Useful for relative ordering of `01/10/11/12/04/15/16/03/06/13/05`.

- `D:\Downloads\concept_views_final\image_09_reaction_well_detail.png`
  - Best reference for reaction well stack.
  - Use for `03/04/12/15/16` layering, gasket compression, and reaction inlet/outlet.

- `D:\Downloads\concept_views_final\image_13_dual_cover.png`
  - Best reference for distinguishing the transparent parts:
    - `05` large hinged protective cover
    - `06` progress window over `13`
    - `16` small fixed reaction-well cover disc

- `D:\Downloads\concept_views_final\image_08_detail.png`
  - Best reference for local `06/13` relationship.
  - Shows `06` as a transparent window directly over `13`, with liquid front and scale ticks.

- `D:\Downloads\concept_views_final\image_07_cap_detail.png`
  - Best reference for `02` cap-plunger geometry.

### Secondary References

These images are useful for visual style or partial relationships but should not override the strong references:

- `D:\Downloads\concept_views_final\image_01_isometric.png`
  - Good overall product appearance.
  - Some callouts are visually noisy or repeated.

- `D:\Downloads\concept_views_final\image_02_top_view.png`
  - Good top-layout reference.
  - Some reaction-layer details are less precise than `image_09`.

- `D:\Downloads\concept_views_final\image_04_right_side.png`
  - Useful for side relationship of `05/06/13/16`.
  - Use only as a side-view helper.

- `D:\Downloads\concept_views_final\image_06_section.png`
  - Useful for fluidic cross-section logic.
  - Do not trust all labels; it mislabels `07`.

### Do Not Use As Engineering Structure References

These images contain label or component-definition errors. They may be used only for visual style, not for CAD dimensions or topology:

- `D:\Downloads\concept_views_final\image_03_front_side.png`
  - Label errors: `02/10` roles are confused.

- `D:\Downloads\concept_views_final\image_11_patent_drawing.png`
  - Major numbering and component meaning errors.

- `D:\Downloads\concept_views_final\image_12_layout_sheet.png`
  - Has a useful manufacturing-sheet style, but the component definitions and `06/13/16` roles are inconsistent with the final agreed logic.

## 2. Missing References / Information

The current image set still lacks enough true CAD data. The following are missing and should be generated or manually defined:

1. A reliable dimensioned top layout with center coordinates.
2. A reliable side-height drawing with exact layer thicknesses.
3. A channel-layout drawing where `06` is dimensionally constrained to sit exactly above `13`.
4. A reaction-well stack dimension drawing for `03/04/12/15/16`.
5. A large hinged-cover dimension drawing for `05/08/09`, including clearance openings for `02` and `07`.
6. A cap-plunger dimension drawing for `02`, including barrel, side slot, and sealing lip.
7. FPCB/electrode interface dimensions: pad count, pitch, width, and trace mapping from `04` to `07`.
8. Exact materials and manufacturable thicknesses.
9. Confirmed final external size. Suggested starting size is 68 mm x 42 mm x 12 mm closed height, but this is not validated from an original engineering source.

## 3. Baseline Dimension Assumptions

If the image model needs approximate numbers, use the following internally consistent starting dimensions. These are concept dimensions, not final manufacturing specifications.

### Overall Cartridge

- `01` base length: `68.0 mm`
- `01` base width: `42.0 mm`
- `01` base body thickness: `6.0 mm`
- Closed total height with cover: `12.0 mm`
- Base corner radius: `4.0 mm`
- Large cover `05` thickness: `1.0 mm`
- Typical transparent window thickness `06/16`: `0.5-0.8 mm`

### Main Coordinate System

Use a top-view coordinate system:

- Origin at center of `01` base.
- X axis left-to-right along the 68 mm length.
- Y axis front-to-back along the 42 mm width.
- Z axis vertical height.
- Front edge is where `07` FPCB contacts are exposed.
- Back edge is where `08/09` hinge is located.

Approximate center positions:

- `02` cap-plunger center: `x=-22 mm`, `y=5 mm`
- `10` collection pad center: `x=-16 mm`, `y=2 mm`
- `03` reaction well center: `x=12 mm`, `y=2 mm`
- `13` downstream wick/progress channel centerline starts near `x=16 mm`, `y=-4 mm`
- `06` progress window center: `x=16 mm`, `y=-12 mm`, directly above `13`
- `07` FPCB contact center: `x=0 mm`, `y=-21 mm`, exposed at front edge
- `08/09` hinge axis: `y=+21 mm`, along rear edge

These coordinates can be adjusted by the model for a clean layout, but all images must remain mutually consistent.

### Suggested Component Sizes

- `02` cap diameter: `12-14 mm`
- `02` barrel diameter: `8-10 mm`
- `02` exposed height above base: `10-14 mm`
- `02` side slot: about `3.0 mm x 4.0 mm`
- `03` reaction well outer diameter: `17-19 mm`
- `03` reaction well inner diameter: `12-14 mm`
- `12` reaction paper disc diameter: `11-13 mm`
- `04` electrode patch disc diameter: `10-12 mm`
- Five electrode pads: `1.5-2.2 mm` diameter each
- `15` gasket outer diameter: `15-18 mm`
- `15` gasket inner diameter: `12-14 mm`
- `16` clear cover disc diameter: `14-17 mm`
- `11` capillary channel width: `2.0-3.0 mm`
- `13` downstream wick width: `3.0-5.0 mm`
- `13` downstream wick length under `06`: `18-24 mm`
- `06` progress window length: `20-24 mm`
- `06` progress window width: `5-7 mm`
- `07` FPCB exposed contact width: `16-22 mm`
- `07` contact pad pitch: `1.5-2.0 mm`
- `07` number of contacts: `6-8`

## 4. Component Numbering To Preserve

Use the final numbering below in every generated dimension image:

```text
01 Base housing
02 Cap-plunger / inlet actuator
03 Reaction well frame / insert
04 Electrode patch
05 Large hinged transparent protective cover
06 Transparent progress window above 13
07 Front FPCB / gold-finger contacts
08 Hinge bracket / hinge knuckles
09 Hinge pin / hinge rod
10 Collection paper pad
11 Capillary channel
12 Reaction paper disc / biochemical zones
13 Downstream wick / progress channel
14 Optional iontophoresis hydrogel pair
15 Reaction gasket ring
16 Small fixed transparent reaction-well cover disc
```

Critical distinctions:

- `05` is the large hinged cover, not the small reaction-well cover.
- `06` is a progress window over `13`, not a lid and not a detached ruler.
- `16` is the small fixed reaction-well cover disc, not hinged.
- `07` is electrical output, not outlet wick.
- `13` is the fluidic downstream wick/progress channel, not electrical contact.

## 5. Required CAD Dimension Image Set

Generate the following dimension/reference images. Keep the same product geometry across all images.

### Dimension Image 01: Master Top Layout With Coordinates

Purpose: define all major X/Y positions and center-to-center distances.

Prompt:

```text
Create a strict CAD-style top orthographic dimension drawing of a compact paper-based microfluidic electrochemical diagnostic cartridge. Use a rounded rectangular base 01, 68.0 mm long and 42.0 mm wide, corner radius 4.0 mm. Show a coordinate grid with origin at the center of the base, X along length and Y along width. Dimension and label the center positions of 02 cap-plunger inlet, 10 collection pad, 11 capillary channel centerline, 03 reaction well center, 13 downstream wick/progress channel centerline, 06 transparent progress window centered directly above 13, 07 front FPCB contacts, and 08/09 rear hinge axis. Show center-to-center distances: 02 to 10, 10 to 03, 03 to 13, 13 to 06, 04 to 07 electrical path. Include component numbers 01-16. Use clean black linework, mm dimensions, extension lines, no perspective, no artistic shading. Keep 05 as a large transparent hinged cover outline with clearance openings for 02 and 07. Keep 16 as a small fixed transparent circular cover disc over 03. Keep 06 directly above 13, not offset.
```

### Dimension Image 02: Side Height And Layer Stack

Purpose: define Z heights and layer thicknesses.

Prompt:

```text
Create a strict CAD-style front side dimension drawing of the same cartridge. Show vertical height dimensions in millimeters. Dimension 01 base thickness 6.0 mm, paper layer thicknesses for 10/11/12/13 around 0.3-0.6 mm, electrode patch 04 thickness around 0.1-0.2 mm, gasket 15 thickness around 0.5-0.8 mm, transparent reaction-well cover disc 16 thickness around 0.5-0.8 mm, progress window 06 thickness around 0.5-0.8 mm, large hinged cover 05 thickness around 1.0 mm, closed total height about 12.0 mm. Show 02 cap-plunger exposed height above base and seating depth into the left socket. Show 08/09 hinge axis height. Show 07 front FPCB contact slot height and clearance. Use labels 01-16. Technical line drawing with sectioned layers and dimension arrows.
```

### Dimension Image 03: Fluidic Channel Layout

Purpose: lock the channel geometry and fix the `06` alignment.

Prompt:

```text
Create a CAD-style top dimension drawing focused only on the fluidic path. Show 10 collection paper pad, 11 capillary channel, 03 reaction well inlet, reaction well outlet notch, 13 downstream wick/progress channel, and 06 transparent progress window directly above 13. Dimension channel widths, channel lengths, pad diameter, transition necks, inlet/outlet notch width, and the overlap length between 06 and 13. Show that the centerline of 06 exactly coincides with the centerline of 13. Show flow arrows: 02 -> 10 -> 11 -> 03 -> 13 -> 06. Suggested dimensions: 11 width 2.5 mm, 13 width 4.0 mm, 06 window 22 mm long x 6 mm wide, 06 centered over the visible 13 segment. Include tolerances and notes: 06 is a transparent window/scale, 13 is the underlying wick/channel. No detached ruler, no offset window.
```

### Dimension Image 04: Reaction Well Stack Detail

Purpose: define `03/04/12/15/16` dimensions and alignment.

Prompt:

```text
Create a detailed CAD-style reaction well stack dimension drawing with top view and section view. Show 03 reaction well frame with outer diameter 18 mm, inner diameter 13 mm, and height around 2-3 mm. Show 12 reaction paper disc diameter around 12 mm and thickness around 0.3-0.5 mm. Show 04 electrode patch disc diameter around 11 mm with five electrodes: three working electrodes, one reference electrode, one counter electrode, with each electrode pad dimensioned. Show 15 gasket ring outer diameter around 17 mm, inner diameter around 13 mm, and thickness around 0.5-0.8 mm. Show 16 small fixed transparent cover disc diameter around 15-17 mm and thickness 0.5-0.8 mm, seated above 15 and compressing/sealing the stack. Dimension inlet from 11 and outlet to 13. Label components 03, 04, 11, 12, 13, 15, 16. Make clear that 16 is not hinged and is separate from large cover 05.
```

### Dimension Image 05: Large Hinged Cover 05

Purpose: define the large cover geometry and clearances.

Prompt:

```text
Create a CAD-style dimension drawing of the large hinged transparent protective cover 05. Show top view and side view of the cover alone plus its relationship to base 01. Dimension outer length and width matching the base, cover thickness about 1.0 mm, perimeter lip, hinge ears, hinge bracket 08, hinge pin 09, hinge axis position, and rear hinge spacing. Show a circular or U-shaped clearance opening for 02 cap-plunger so the user can press/twist 02 while the cover is closed. Show a front-edge clearance notch for 07 FPCB contacts. Show optional local pressure ribs or pads above paper layers, but keep the small reaction-well clear cover as separate part 16. Label 05, 08, 09, and contextual 02, 06, 07, 16. Technical transparent plastic cover dimension sheet, mm units.
```

### Dimension Image 06: Cap-Plunger 02 Detail

Purpose: define the inlet actuator geometry.

Prompt:

```text
Create a CAD-style dimension drawing of component 02 cap-plunger / inlet actuator. Include front view, top view, and section view. Dimension top cap diameter 12-14 mm, cap height 3-4 mm, faceted polygonal grip skirt with 14-20 broad facets, smooth barrel diameter 8-10 mm, barrel height 8-12 mm, side rectangular slot/window around 3 x 4 mm, bottom sealing lip diameter and height, insertion depth into the 01 left socket, and clearance to the socket. Show ghosted 01 socket below it. Make it a faceted bottle-cap-like plunger, not a gear and not a screw. Label top press surface, faceted grip skirt, barrel, side slot, sealing lip, and socket interface.
```

### Dimension Image 07: FPCB And Electrode Interface

Purpose: define electrical path and contact geometry.

Prompt:

```text
Create a CAD-style electrical interface dimension drawing. Show electrode patch 04 inside reaction well 03 with five electrodes: three working electrodes for GLU/CRE/UA, one reference electrode, and one counter electrode. Show conductive traces from 04 to front FPCB/gold-finger contacts 07. Dimension 07 contact count, pad width, pad length, pitch, exposed length, and front-edge notch clearance in cover 05. Show that 07 is separate from fluidic progress window 06 and downstream channel 13. Use gold color for electrical path and blue for fluid path only as a small overlay. Label 04, 07, 05 notch, 03, 06, 13. Technical top view with dimensions.
```

### Dimension Image 08: Exploded Stack With Thickness Table

Purpose: lock assembly order and layer thicknesses.

Prompt:

```text
Create a manufacturing-style exploded assembly dimension sheet with all layers separated vertically and a thickness table. Show bottom-to-top order: 01 base housing, 10 collection pad, 11 capillary channel, 13 downstream wick, 04 electrode patch, 12 reaction paper disc, 15 gasket ring, 16 small reaction-well clear cover disc, 03 reaction well frame, 06 progress window above 13, 02 cap-plunger, 05 large hinged protective cover with 08 hinge bracket and 09 hinge pin, 07 FPCB contacts at front. Include approximate thicknesses for each layer and notes about alignment constraints. Use component numbers 01-16. Technical exploded CAD drawing, no artistic rendering.
```

### Dimension Image 09: Closed Assembly Clearance Drawing

Purpose: ensure the cover does not block `02`, `06`, `07`, or `16`.

Prompt:

```text
Create a CAD-style closed-assembly clearance drawing. Show the cartridge with large cover 05 closed. Use transparent cover rendering and dimension the clearance around 02 cap-plunger, clearance notch for 07 FPCB contacts, compression area over 16 reaction-well cover disc, and visibility/access to 06 progress window. Include side and top views. Show minimum clearances and no-interference notes. Labels 01-16. Make clear that 02 remains user-accessible, 07 remains externally connectable, 06 remains visible, and 16 remains fixed over the reaction well.
```

### Dimension Image 10: Datum And Mate Reference Drawing For SolidWorks

Purpose: define CAD constraints for assembly construction.

Prompt:

```text
Create a SolidWorks-oriented datum and mate reference drawing for the cartridge assembly. Define base datum planes: top plane of 01, centerline of 11 capillary channel, centerline of 13 downstream channel, center axis of 02 inlet socket, center axis of 03 reaction well, hinge axis 09, front FPCB datum edge for 07. Show recommended mates: 02 concentric with left socket and seated with bottom lip; 03 concentric with reaction socket; 04/12/15/16 concentric with 03; 06 coincident/flush above 13 with centerline alignment; 05 hinged about 09 with clearance for 02/07; 07 fixed at front edge. Include component labels 01-16 and clear datum symbols. Technical CAD reference sheet.
```

## 6. Universal Negative Prompt

Use this negative prompt for all dimension images:

```text
Do not make decorative renderings. Do not invent inconsistent dimensions between views. Do not change component numbering. Do not confuse 05, 06, and 16. Do not make 06 a detached ruler or place it away from 13. Do not make 16 a hinged lid. Do not block 02 or 07 with the large cover 05. Do not mislabel 07 as outlet wick. Do not mislabel 13 as electrical contacts. Do not make 02 gear-shaped. Do not hide dimensions. Do not omit inlet and outlet notches around reaction well. Do not omit centerlines, datums, or mm units.
```

## 7. Suggested Generation Order

Generate the dimension set in this order:

1. `Dimension Image 01`: master top layout with coordinates.
2. `Dimension Image 03`: fluidic channel layout, because it locks `06` over `13`.
3. `Dimension Image 04`: reaction well stack detail.
4. `Dimension Image 02`: side height and layer stack.
5. `Dimension Image 05`: large cover `05` clearances.
6. `Dimension Image 06`: cap-plunger `02` detail.
7. `Dimension Image 07`: FPCB/electrode interface.
8. `Dimension Image 08`: exploded thickness table.
9. `Dimension Image 09`: closed assembly clearance.
10. `Dimension Image 10`: SolidWorks datum/mate reference.

## 8. Important Caution

Text-to-image dimension drawings often contain inconsistent or fake numbers. Treat generated dimensions as a visual draft only. After selecting the best drawings, convert them into one manually controlled parameter table before rebuilding SolidWorks.

The final CAD should use one authoritative parameter set, not numbers copied blindly from image labels.

## 9. One-Sentence Core Prompt

```text
Generate a consistent set of CAD-style dimension drawings for a 68 mm x 42 mm x 12 mm paper-based microfluidic electrochemical cartridge with components 01-16: define top layout coordinates, side heights, fluidic channel dimensions, reaction well stack 03/04/12/15/16, cap-plunger 02, progress window 06 exactly over downstream wick 13, FPCB contacts 07, large hinged cover 05 with clearances for 02 and 07, hinge 08/09, exploded thickness table, and SolidWorks datum/mate references; use mm dimensions, centerlines, datums, and consistent component numbering, with no detached ruler and no mislabeled parts.
```
