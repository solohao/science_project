# Multi-Reference Authoritative Master Image Prompt

## Objective

Generate one corrected master engineering image that becomes the only visual authority for all later top, side, section, exploded, component-detail, and SolidWorks reference images.

This is a reference-synthesis task, not a creative redesign. The supplied images have different responsibilities and are not equal authorities. Resolve conflicts using the hierarchy in this document. Do not average contradictory layouts or dimensions.

## Attach These Four Images

Attach these four images to the same image-generation request:

```text
1. D:\Downloads\concept_views_dimensions\dim_09_closed_clearance.png
2. D:\Downloads\concept_views_dimensions\dim_07_fpcb_interface.png
3. D:\Downloads\concept_views_dimensions\dim_10_datum_mate.png
4. D:\Downloads\concept_views_dimensions\dim_08_exploded_stack.png
```

Do not attach earlier concept images in this generation round. Do not attach `dim_01`, `dim_02`, or `dim_03` because their conflicting dimensions may cause the model to recombine old layouts.

## Authority Hierarchy

When the reference images disagree, obey this exact priority:

### Authority 1: `dim_09_closed_clearance.png`

Use it for:

- Closed product architecture.
- Relative planar positions of `02`, `03`, `05`, `06`, `07`, `08`, `09`, and `16`.
- Cap-plunger access through the large cover.
- Progress-window visibility.
- Reaction-well cover retention/compression.
- Connector accessibility.
- Closed-state clearances and non-interference.

Do not copy its bottom/front connector position. The final connector location is overridden by Authority 2 and must be on the right end of the cartridge.

### Authority 2: `dim_07_fpcb_interface.png`

Use it for:

- Right-end location and orientation of `07`.
- Five-electrode arrangement in `04`.
- Conductive trace routing from `04` to `07`.
- Six-contact nominal FPCB/gold-finger interface.
- Separation of gold electrical paths and blue fluid paths.
- Dry electrical region around `07`.

Do not copy its 66 mm overall length. Do not let the downstream wet region touch the connector.

### Authority 3: `dim_10_datum_mate.png`

Use it for:

- SolidWorks datum logic.
- `02` inlet axis.
- `03` reaction-well axis.
- Shared centerline of `13` and `06`.
- Rear hinge axis `09`.
- `04/12/15/16` coaxial relationship with `03`.
- Fixed, concentric, coincident, hinge, and clearance relationships.

Rename the `07` datum as `Connector Datum G`, not `Front Edge Datum`, because `07` is on the right end in the final architecture.

### Authority 4: `dim_08_exploded_stack.png`

Use it only for:

- Exploded drawing style.
- Component separation and layer readability.
- Reaction-well layer order.
- Paper-fluidic insert visibility.
- Transparent-cover and hinge component presentation.

Do not copy:

- Its alignment of `02` above `03/16`.
- Its 76/78 mm dimensional conflict.
- Its 22.9 mm assembled-height statement.
- Its planar component positions when they conflict with `dim_09`.
- Its paper-layer thickness table.

## Written Constraints Override All Images

The following written rules override every attached image.

### Final Functional Architecture

```text
Fluid path:
02 -> 10 -> 11 -> 03/12/04 -> 13 -> visible region under 06

Electrical path:
04 -> insulated conductive traces -> 07 -> external reusable reader PCB
```

The disposable cartridge contains electrode patch `04`, insulated traces, and cartridge-side FPCB/gold-finger contacts `07`. It does not contain the complete reader PCB, potentiostat, MCU, battery, or display.

### Final Component Numbering

```text
01 Base housing
02 Cap-plunger / sample inlet actuator
03 Primary reaction-well frame
04 Five-electrode electrochemical patch
05 Large transparent hinged protective cover
06 Transparent progress/readout window
07 Right-end FPCB / gold-finger contacts
08 Rear hinge brackets / knuckles
09 Rear hinge pin / rod
10 Collection paper pad
11 Capillary paper channel
12 Reaction paper disc / biochemical zones
13 Downstream wick / progress channel
14 Optional iontophoresis hydrogel pair; omit from the main image unless it can be shown without ambiguity
15 Compressible reaction gasket ring
16 Small fixed transparent reaction-well cover disc
```

### Final Planar Layout

Use one elongated rounded-rectangle cartridge. The long axis is X, left to right. The short axis is Y, front to rear. The top plane of `01` is Datum A.

Arrange the modules from left to right:

```text
Left inlet region:
02 above its own inlet socket, with 10 immediately below/downstream.

Central transport region:
11 continuously connects 10 to the inlet of 03.

Central reaction region:
03 contains the coaxial 04/12/15/16 stack.

Right downstream region:
13 exits 03 and continues beneath 06.

Right-end dry electrical region:
07 protrudes from the right end and connects to an external reader.
```

`02` and `03` must be separate circular functional zones. They must not be coaxial and must not share the same socket.

There is only one primary electrochemical reaction well: `03`. Any downstream circular widening of `13` is a terminal absorbent, wetting, or visible readout zone, not a second electrochemical reaction well. Do not add a second electrode stack.

### Nominal Master Envelope

For this master architectural image, use one nominal envelope consistently:

```text
01 base body: 68.0 mm long x 42.0 mm wide
01 corner radius: R4.0 mm
05 cover: approximately 66.0 mm x 40.0 mm, inset from the base perimeter
Maximum closed local height including 02: no more than 13.5 mm
05 transparent cover nominal thickness: approximately 1.0 mm
```

The exposed right-end `07` contact tail may extend approximately 3.5-4.0 mm beyond the 68.0 mm base body. If overall length including the contact tail is shown, label it separately as approximately 72.0 mm. Never confuse base-body length with overall length including the connector.

Do not show any competing overall dimensions such as 66, 76, or 78 mm for the base body. Do not show 19.5 or 22.9 mm as the closed product height.

### Reaction-Well Stack

Show one coaxial stack centered on Axis E of `03`:

```text
16 small fixed transparent cover disc
15 compressible gasket ring
12 reaction paper disc
04 five-electrode patch
03 reaction-well frame / supporting recess
01 base support
```

Use this nominal relationship:

```text
03 outer diameter: approximately 18.0 mm
03 inner opening: approximately 13.0 mm
04 patch diameter: approximately 11.0 mm
12 paper disc diameter: approximately 12.0 mm
15 gasket OD/ID: approximately 17.0/13.0 mm
16 clear disc diameter: approximately 15.8 mm
```

`16` is fixed or press-fit over the reaction stack and provides the primary local seal. `05` may have a shallow local pressure pad above `16`, but it must not replace `16`, merge with `16`, or apply uncontrolled interference. Show a controlled compression stop.

### Fluidic Path

Use blue to show the fluid path. Show physical continuity at every interface:

```text
02 outlet touches 10
10 outlet touches 11
11 enters the inlet notch of 03
03 has a separate outlet notch
03 outlet touches 13
13 lies directly beneath 06
```

Use approximately:

```text
11 channel width: 2.5 mm
13 channel width: 4.0 mm
Visible 13 length beneath 06: approximately 18-22 mm
06 window: approximately 22-24 mm long x 6-8 mm wide
```

The centerline of `06` must exactly coincide with the centerline of `13`. Use one shared datum/centerline C. Show scale ticks on `06` along the fluid-flow direction. Show a visible wetting front or color-change progression through the window.

`06` is not a loose ruler, removable strip, lid, or hinged component.

### Electrical Path And Right-End Interface

Use gold to show the electrical path. Use the five-electrode configuration from `dim_07`:

```text
Three working electrodes: GLU, CRE, UA
One reference electrode
One counter electrode
```

Route insulated traces from `04` to six nominal contacts in `07`. Keep the electrical routing in a dry, insulated layer or dry planar lane. Keep it physically separated from `13` and the wet reaction region.

Use approximately:

```text
07 contact count: 6
Contact pad width: 0.80 mm
Contact pitch: approximately 1.5-2.0 mm
Exposed contact length: approximately 3.5 mm
FPC thickness: approximately 0.10-0.30 mm
Minimum dry barrier/clearance from 13 or any liquid path: 2.0 mm
```

Place `07` at the right end in every view. Do not place another `07` on the bottom/front edge. Do not duplicate the connector. Label its assembly reference as Connector Datum G.

### Large Cover And Hinge

`05` is the only large hinged cover. It is transparent and covers the wet paper region while preserving visibility and access.

It must include:

- A circular or U-shaped clearance opening around `02`, with at least 0.5 mm radial clearance.
- A clear viewing region for `06`.
- A right-end notch that leaves `07` fully connectable.
- A controlled local pressure pad or clearance above `16`.
- No interference with `02`, `06`, `07`, or `16` in the closed position.

Place `08/09` along the rear edge. Use `09` as the hinge axis, Datum F. Show `05` rotating about `09`.

## Required Output: One New Unique Master Source Image

Create one high-resolution landscape engineering reference sheet. It must contain four synchronized views of the same exact assembly:

1. **Closed transparent isometric view**
   - Shows the final product form.
   - Shows `02` accessible, `06` visible, `07` exposed at the right end, and `05` closed.

2. **Transparent top orthographic master view**
   - This is the primary positional authority.
   - Shows all module centers, fluid path, electrical path, shared centerline C, and right-end Connector Datum G.

3. **Controlled exploded isometric view**
   - Preserves the exact X/Y positions from the top master view.
   - Separates parts only in Z for readability.
   - Does not align unrelated components into a false common axis.

4. **Longitudinal or local section view**
   - Shows `02/10/11`, `03/04/12/15/16`, `13/06`, cover `05`, and dry electrical layer to `07`.

Include a compact invariant panel containing only:

```text
01 base: 68 x 42 mm, R4
07: right-end external reader interface
Fluid: 02 -> 10 -> 11 -> 03 -> 13 -> 06
Electrical: 04 -> 07
03: one primary electrochemical reaction well
06 centerline = 13 centerline
05 = large hinged cover
16 = small fixed reaction-well clear disc
```

Use clean black CAD linework on a white background. Use restrained transparent blue for clear plastic, pale cellulose for paper, blue for fluid flow, dark gray for electrodes, and gold for conductive traces and contact pads. Use readable labels, centerlines, datum symbols, and minimal dimensions. Prioritize geometric consistency over decorative realism.

The new generated image must be self-contained. After approval, this new image alone will become the visual authority for all later generations. The four original attachment images will no longer be supplied to downstream image-generation steps.

## Copy-Paste Main Prompt

```text
Using the four attached engineering images, synthesize one corrected, internally consistent master reference sheet for a paper-based microfluidic electrochemical diagnostic cartridge. Do not average conflicting references. Follow this authority hierarchy: dim_09_closed_clearance controls the closed assembly, component positions, cover access, and clearances; dim_07_fpcb_interface controls the right-end FPCB/gold-finger connector, five-electrode layout, conductive traces, and electrical/fluid separation; dim_10_datum_mate controls axes, shared centerlines, hinge datum, coaxial reaction-stack relationships, and SolidWorks mate logic; dim_08_exploded_stack controls only exploded-view style and layer readability, not planar positions, overall dimensions, or cap-plunger alignment.

Use one 68.0 x 42.0 mm rounded rectangular base 01 with R4 corners and one inset approximately 66.0 x 40.0 mm transparent hinged cover 05. Arrange one continuous fluid path from left to right: 02 separate cap-plunger inlet -> 10 collection pad -> 11 capillary channel -> one primary reaction well 03 containing 04/12/15/16 -> downstream wick 13 -> visible progress region directly beneath 06. Keep 02 separate from 03 and never place it above 16. Show only one electrochemical reaction well. Any downstream circular widening belongs to 13 and is an absorbent/readout zone, not a second electrode well.

Place one six-contact FPCB/gold-finger interface 07 only at the right end. Route gold insulated traces from the five electrodes in 04 to 07. Keep the gold electrical route physically separated from the blue fluid route by a dry insulated region with at least 2 mm clearance. 07 connects to an external reusable reader PCB; do not place a complete PCB inside the disposable cartridge.

Make 06 a fixed transparent progress window approximately 22-24 x 6-8 mm directly above 13. The centerline of 06 must exactly coincide with the centerline of 13 and use one shared datum C. Show scale ticks and a visible wetting front. Make 16 a separate small fixed transparent cover disc over the coaxial 03/04/12/15 stack. Make 05 the only large hinged cover, rotating about rear hinge 08/09, with access clearance for 02, visibility for 06, a controlled pressure/clearance feature above 16, and a right-end notch that leaves 07 fully connectable.

Produce one high-resolution landscape engineering sheet with four synchronized views of the exact same geometry: a closed transparent isometric view, a transparent top orthographic master view, a controlled Z-direction exploded isometric view that preserves actual X/Y positions, and a longitudinal/local section view. Show final component labels 01-16, blue fluid paths, gold electrical paths, datum A top plane, shared centerline C for 13/06, reaction axis E, hinge axis F, and right-end Connector Datum G. Use minimal consistent dimensions and a compact invariant panel. This output is the future unique visual authority, so no view may introduce a different connector location, different overall dimension, duplicate component, disconnected path, or changed component meaning.
```

## Negative Prompt

```text
No independent redesign. No averaging of conflicting source images. No bottom/front FPCB connector. No duplicate FPCB connector. No complete PCB inside the disposable cartridge. No 66, 76, or 78 mm base-body dimension; use 68 mm only. No 19.5 or 22.9 mm closed height. No 02 above 03 or 16. No shared axis between 02 and the reaction stack. No disconnected 10/11/03/13 fluid path. No second electrochemical reaction well. No second electrode stack in the downstream readout zone. No detached ruler. No 06 away from 13. No second hinged cover. No large circular 05. No hinged 16. No wet channel touching 07. No electrical traces crossing an unsealed wet channel. No mislabeled 07 outlet wick. No mislabeled 13 electrical contact. No gear-shaped or screw-shaped 02. No inconsistent geometry between top, isometric, exploded, and section views. No false vertical exploded alignment of unrelated parts. No random dimensions, illegible tables, duplicated labels, floating layers, decorative marketing background, or hidden interfaces.
```

## Acceptance Checklist

Approve the generated image as the unique authority only when all statements are true:

- The base is consistently `68 x 42 mm` in every view.
- `07` appears once and only on the right end.
- `02` and `03` are separate circular functional zones.
- `02 -> 10 -> 11 -> 03 -> 13` is visibly continuous.
- `03` is the only electrochemical reaction well.
- `04/12/15/16` are coaxial with `03`.
- `06` is centered directly above `13`.
- Conductive traces visibly connect `04` to `07`.
- A dry barrier separates `07` and its traces from the wet path.
- `05`, `06`, and `16` remain three distinct components.
- `05` clears `02`, preserves visibility of `06`, and leaves `07` connectable.
- `08/09` form one rear hinge system.
- The exploded view changes Z only and preserves the top-view X/Y positions.
- All four views show the same assembly.
- No old conflicting dimension or connector location remains.
