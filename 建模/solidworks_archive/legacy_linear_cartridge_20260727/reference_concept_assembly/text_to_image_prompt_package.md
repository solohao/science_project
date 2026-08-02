# Text-To-Image Prompt Package For Product Concept Views

This document is intended to be submitted to a text-to-image or image-to-image model to generate a complete set of consistent reference images for rebuilding the product as a SolidWorks assembly.

The goal is not a decorative marketing render. The goal is to obtain technically useful multi-view concept images: top view, side view, exploded view, section view, and detailed component views. The generated images should clarify the functional topology, layer stack, component positions, and internal microfluidic route.

## 1. Product Concept Summary

Design a compact paper-based microfluidic and electrochemical diagnostic cartridge. The device receives sweat/sample or reagent through a left-side cap-plunger inlet, transports fluid through internal paper/capillary channels, performs biochemical/electrochemical detection in a right-side circular reaction well, and displays downstream liquid-front progress through a transparent progress window located directly above the downstream channel.

The product is a small rectangular cartridge with rounded corners, similar to a lab-on-paper diagnostic device or disposable biochemical sensor cartridge. It contains visible plastic housing features, paper microfluidic layers, electrodes, a reaction well, a large transparent hinged protective cover, a smaller fixed transparent reaction-well cover disc, an inlet actuator, and an integrated progress display window.

Primary functional flow:

```text
02 cap-plunger inlet
    -> 10 collection paper pad
    -> 11 capillary channel
    -> 03 reaction well / 12 reaction paper / 04 electrode patch / 15 gasket / 16 reaction-well clear cover disc
    -> 13 downstream wick or progress channel
    -> 06 transparent progress window with scale markings directly above the channel
    -> 07 electrical/FPCB contact region
```

The most important design rules: `05` is the large hinged transparent protective cover; `16` is the small fixed transparent reaction-well observation/pressure cover; `06` is the transparent progress window directly above the downstream channel. Do not merge these three functions into one ambiguous part.

## 2. Required Component Definitions

Use these component numbers consistently across all generated images.

### 01 Base Housing

Function: fixed cartridge body and carrier for all modules.

Appearance:
- Rounded rectangular base, approximately credit-card-like but thicker.
- Low-profile plastic body.
- Has left inlet socket, right circular reaction well recess, internal shallow channel grooves, downstream progress channel recess, front electrical contact area, and hinge support.

Functional requirements:
- Contains an internal groove/channel from left inlet to right reaction well.
- Contains a downstream groove/channel from reaction well outlet to progress display region.
- Has a recess or transparent-window seat for `06` directly above the downstream channel.

### 02 Cap-Plunger / Inlet Actuator

Function: user-operated cap, plunger, or rotary actuator for sample/reagent input.

Appearance:
- Located on the left side of the base.
- Top flat circular disk.
- Upper side is a faceted polygonal cap edge, like a reagent vial cap or bottle cap, not a gear.
- Smooth cylindrical barrel below the cap.
- Side rectangular slot/window/notch on the barrel.
- Thin bottom sealing/retaining lip.

Functional requirements:
- Bottom barrel enters or seats into left socket in `01`.
- Cap remains above the base.
- It may be pressable or twistable.
- Should align concentrically with collection pad `10`.

Important negative requirement:
- Do not make `02` look like a gear, screw head, knob with teeth, or mechanical cog.

### 03 Reaction Well Insert

Function: circular reaction chamber frame.

Appearance:
- Circular annular ring on the right side of the base.
- Seated in the base, not floating.
- Holds the electrode/reaction paper stack.
- Has a small outlet notch or microchannel exit on the downstream side toward `13`.

Functional requirements:
- Concentric with `04`, `12`, and `15`.
- Has an inlet from `11` and outlet to `13`.
- Should not be blocked by `06`.

### 04 Sensor Electrode Patch

Function: electrochemical sensing electrodes.

Appearance:
- Circular patch or disk inside `03`.
- Contains five small circular electrode pads: three working electrodes plus reference/counter electrodes.
- May have thin conductive traces leading toward `07`.

Functional requirements:
- Centered inside reaction well.
- Visible enough to show electrochemical readout function.

### 05 Large Hinged Transparent Protective Cover

Function: main hinged cover for the wet paper-microfluidic region. It protects and compresses the cartridge layers during use.

Appearance:
- Large transparent rectangular cover with rounded corners, matching the base outline.
- Hinged at the rear/back side by `08` hinge bracket and `09` hinge pin.
- Shown open in isometric/exploded views and optionally closed in side views.
- Includes a circular or U-shaped clearance opening around `02` so the cap-plunger can remain accessible.
- Includes a front-edge clearance notch for `07` FPCB/gold-finger contacts.
- May include subtle molded ribs, a pressure pad, or a circular pressure feature above the reaction well, but it is not the small reaction-well cover itself.

Functional requirements:
- Covers and protects `10`, `11`, `12`, `13`, `06`, and the reaction-well area.
- Helps press the paper/gasket stack down.
- Does not block operation of `02`.
- Does not cover or obstruct insertion/connection at `07`.
- Visually relates to `08` hinge bracket and `09` hinge pin.

### 06 Transparent Progress Window / Scale Layer

Function: transparent progress/readout window directly above downstream channel `13`. It is a window/scale, not a lid.

This is one of the most important parts.

Appearance:
- A thin transparent or translucent rectangular/oblique window integrated into the base top surface or into the large cover `05` as a local clear scale zone.
- Contains short scale tick marks or graduation marks.
- The tick marks are centered over the visible channel, not hanging outside the window.
- It should look embedded or seated in a shallow recess, not like a separate loose ruler and not like another hinged cover.

Functional requirements:
- Must sit directly over `13` downstream wick/progress channel.
- Must follow the same centerline direction as the channel.
- Must show the channel underneath, such as a translucent strip, colored liquid front, or paper wick visible below.
- Start point aligns with beginning of downstream progress segment.
- End point aligns with downstream end of the channel.
- It must not overlap the cap-plunger `02`, reaction well `03`, or electrical contact `07`.

Important negative requirement:
- Do not place `06` away from the channel.
- Do not make it a detached ruler floating on the right side.
- Do not rotate it upright.
- Do not let tick marks extend outside the window in a random direction.

### 07 Electrical / FPCB Contact Region

Function: electronic interface for electrode readout.

Appearance:
- Gold-finger or conductive contact pads near the front edge of the device.
- Thin parallel rectangular pads.
- Visually distinct from fluidic channels and progress marks.

Functional requirements:
- Should connect visually or logically to electrode patch `04` through traces.
- Should not be confused with `06` progress scale.
- Should be near front edge as an interface region.

### 08 Hinge Base Bracket

Function: support bracket for lid hinge.

Appearance:
- Two small upright supports behind reaction well.
- Anchored to base.

### 09 Hinge Pin

Function: hinge axis for lid.

Appearance:
- Horizontal pin/bar through or above `08` hinge supports.
- Aligns with `05` lid ears.

### 10 Collection Paper Pad

Function: first paper pad receiving liquid from `02`.

Appearance:
- Small circular or rounded paper pad under/near `02` in the left inlet socket.
- May be visible in exploded view or cutaway.

Functional requirements:
- Centered below `02`.
- Connects to `11`.

### 11 Capillary Channel

Function: paper/capillary strip carrying liquid from inlet pad to reaction well.

Appearance:
- Thin paper strip or shallow microfluidic channel from left inlet to right reaction well.
- May be visible as a white paper strip or translucent channel in cutaway/top view.

Functional requirements:
- Starts at `10`.
- Ends at `03/12/04/15` reaction stack.
- Should be physically connected, not just visually near.

### 12 Reaction Paper Disc

Function: paper biochemical reaction layer containing GLU/CRE/UA detection zones.

Appearance:
- Circular paper disc inside reaction well.
- Three main reagent zones labeled or visually separated.
- Two smaller reference/counter zones.

Functional requirements:
- Concentric with `03`.
- Sits above or around electrode layer `04`.

### 13 Downstream Wick / Progress Channel

Function: pulls liquid after reaction and provides the channel observed by `06`.

Appearance:
- Oblique downstream paper strip or narrow channel from reaction outlet to progress display window.
- It should be directly under `06`.
- Can show colored liquid front progressing along it.

Functional requirements:
- Starts at reaction well outlet notch.
- Continues under `06`.
- Ends near the edge of the progress window.

### 14 Iontophoresis Hydrogel Pair

Function: optional sweat induction gel pads.

Appearance:
- Pair of small round gel pads near left/front area or underside interface.
- Can be shown in exploded or internal view.

Functional requirements:
- Optional; should not dominate the main cartridge if not central.

### 15 Reaction Gasket Ring

Function: sealing/spacer ring around reaction paper/electrode stack.

Appearance:
- Thin circular gasket ring inside or under `03`.
- Defines sealing boundary.
- Works with `16` to seal and compress the reaction zone.

### 16 Reaction-Well Clear Cover Disc

Function: small fixed transparent cover/pressure disc over the reaction well. It is a local observation and compression cover for `03/04/12/15`, not a hinged lid.

Appearance:
- Small transparent circular glass/PMMA/PC disc seated into or above the reaction well opening.
- Covers only the reaction well area.
- May be held by `03` reaction well ring, `15` gasket, adhesive film, snap ring, or compression from the large hinged cover `05`.
- Allows visual observation of the reaction paper/electrode area.

Functional requirements:
- Sits above `12` reaction paper and `04` electrode patch, with `15` gasket providing sealing/compression.
- Does not have a hinge.
- Must be distinct from the large hinged cover `05`.
- Must be distinct from `06`, which is the downstream progress window.

## 3. Global Geometry And Layout Requirements

Use a consistent coordinate logic across images:

- Left side: inlet actuator `02`, collection pad `10`, optional hydrogel pads `14`.
- Center-left to center-right: capillary channel `11`.
- Right side: reaction well `03`, sensor/electrode stack `04/12/15`, small fixed reaction-well clear cover `16`, and large hinged cover `05` above the wet region.
- Downstream/front-right from reaction well: wick/progress channel `13`.
- Directly above `13`: transparent progress window `06` with scale marks.
- Front edge: electrical contact pads `07`.
- Behind reaction well: hinge bracket `08` and hinge pin `09` for large cover `05`.

Layer stack from bottom to top:

```text
01 plastic base with shallow channel recesses
10/11/12/13 paper microfluidic layer
04 electrode patch and conductive traces
15 gasket/seal around reaction well
16 small transparent reaction-well cover disc over 03/12/04/15
03 reaction well ring/frame
06 transparent progress window over 13 only
02 cap-plunger over left inlet
05 large hinged transparent protective cover over wet/paper region, with clearance for 02 and 07
```

The progress window `06` must be shown as an observation/scale layer above the downstream channel, not as a random external strip. The local reaction-well cover is `16`. The large hinged protective cover is `05`.

## 4. Visual Style Requirements

Preferred style:

- Technical product concept rendering.
- Clean CAD-like render or patent-style industrial design illustration.
- White or light gray plastic base.
- Transparent or slightly bluish clear plastic for `05`, `06`, and `16`; use different transparency/outline treatment so their functions remain distinct.
- White/off-white paper channels.
- Pale blue or light cyan liquid front in the channel for visibility.
- Gold or copper for electrical contacts/traces.
- Dark gray/black outlines are acceptable.
- Use component labels `01` to `16` with leader lines.

Avoid:

- Marketing hero lighting.
- Decorative sci-fi shapes.
- Random circuit boards dominating the design.
- Gear-like cap for `02`.
- Detached ruler for `06`.
- Floating or vertical progress strip.
- Unconnected paper strips.
- Ambiguous fluid direction.

## 5. Required Image Set

Generate the following images as a consistent set. All images must depict the same product and same component relationships.

### Image 1: Overall Isometric Product View

Purpose: show the complete assembled product.

Prompt:

```text
Create a clean CAD-style isometric rendering of a compact paper-based microfluidic electrochemical diagnostic cartridge. Use a rounded rectangular light gray plastic base labeled 01. On the left side place a seated cap-plunger inlet labeled 02, with a flat circular top, faceted bottle-cap-like skirt, smooth cylindrical barrel, side rectangular slot, and bottom sealing lip. On the right side place a circular reaction well labeled 03 containing five circular electrode pads labeled 04, reaction paper labeled 12, gasket ring labeled 15, and a small fixed transparent reaction-well cover disc labeled 16. Show a large transparent hinged protective cover labeled 05 opened above the wet/paper region, connected to hinge supports 08 and hinge pin 09 behind the device; this large cover has clearance for 02 and front contacts 07. Show a visible internal capillary channel 11 from the left inlet/collection pad 10 to the reaction well. From the reaction well outlet, show a downstream wick/progress channel 13 running toward the front-right edge. Directly above this downstream channel place a transparent embedded progress window labeled 06 with centered tick marks aligned with the channel direction. Place electrical FPCB gold-finger contacts labeled 07 near the front edge, clearly separate from the progress window. Add labels 01-16 with leader lines. Technical CAD render, white/gray plastic, translucent covers/windows, paper microfluidic strips, copper/gold contacts, accurate functional layout, no detached ruler, no gear cap.
```

### Image 2: Top Orthographic View

Purpose: verify plan layout and channel alignment.

Prompt:

```text
Generate a strict top orthographic engineering view of the same microfluidic diagnostic cartridge. Show the rounded rectangular base 01. Place 02 on the left inlet, exposed through a clearance opening in the large hinged transparent cover 05. Show 10 directly beneath the inlet, 11 as a straight or gently routed capillary channel from 10 to the right reaction well 03. Inside 03 show the electrode patch 04, reaction paper disc 12, gasket ring 15, and small fixed transparent reaction-well cover disc 16. Show a clear outlet notch on the front-right/downstream side of 03. From that outlet, draw downstream wick/channel 13. Place transparent progress window 06 directly centered above 13, with scale tick marks centered over the channel and parallel/perpendicular as a proper readable scale. Place FPCB contacts 07 at the front edge, separate from 06 and exposed through a notch in 05. Show hinge parts 05, 08, 09 behind the wet region. Use clean linework, component numbers 01-16, and arrows showing fluid flow direction: 02 -> 10 -> 11 -> 03 -> 13 -> 06.
```

### Image 3: Front Side View

Purpose: verify height relationships.

Prompt:

```text
Generate a front side orthographic view of the same cartridge. Show base 01 as a low rectangular body. Show 02 seated on the left socket with its barrel and cap above the base, not hanging below. Show the reaction well 03 on the right with local gasket 15 and small fixed transparent reaction-well cover disc 16 above the reaction stack. Show the large hinged transparent protective cover 05 open above/behind the wet region with hinge supports 08/09. Show 06 as a thin transparent progress window lying flush on the top surface over downstream channel 13, not floating and not vertical. Show 07 as front-edge gold-finger contacts exposed outside the cover. Emphasize correct vertical stack: base, paper channel, transparent progress window, cap-plunger, reaction well, small cover disc 16, large hinged cover 05. Technical side view, labeled components 01-16.
```

### Image 4: Right Side View

Purpose: verify lid and reaction well/lid relationship.

Prompt:

```text
Generate a right side orthographic engineering view of the cartridge. Focus on the circular reaction well 03, electrode/reaction stack 04/12/15, small transparent reaction-well cover disc 16, downstream channel 13, transparent progress window 06 above 13, and large open hinged protective cover 05 supported by hinge bracket 08 and hinge pin 09. Show 06 lying flat on the base top surface above the fluid channel, and show 16 as a separate local transparent disc over the reaction well. Use labels 01-16 and clean outlines.
```

### Image 5: Exploded Assembly View

Purpose: clarify layer order and part hierarchy.

Prompt:

```text
Create an exploded CAD assembly view of the diagnostic cartridge, vertically separated by layers. Bottom: base housing 01 with molded channel grooves and sockets. Above it: paper collection pad 10, capillary channel 11, reaction paper disc 12, downstream wick/progress channel 13, and optional hydrogel pair 14. Above reaction area: electrode patch 04 and gasket ring 15. Around reaction area: reaction well ring 03. Above the reaction well stack: small fixed transparent reaction-well cover disc 16. Above downstream wick: transparent progress window 06 with centered scale ticks, aligned exactly over 13. Above left inlet: cap-plunger 02. Top layer: large transparent hinged protective cover 05, hinge bracket 08, hinge pin 09, with openings/clearance for 02 and 07. Front edge: electrical contacts 07. Include arrows showing assembly direction and fluid flow direction. Labels 01-16. Technical exploded view, no decorative elements.
```

### Image 6: Section Cut Through Fluid Path

Purpose: show `06` above the channel.

Prompt:

```text
Generate a longitudinal section cut through the fluid path of the cartridge. The cut should pass through the left inlet 02, collection pad 10, capillary channel 11, reaction well 03 with reaction paper 12, electrode patch 04, gasket ring 15, small transparent reaction-well cover disc 16, downstream wick/channel 13, and transparent progress window 06 above 13. Show the base 01 with shallow recessed grooves. Show liquid moving from left to right/downstream. Show 06 directly above the downstream channel as a clear observation window with tick marks on top. Show the large hinged protective cover 05 above the wet region as a separate top cover layer. Label all layers 01-16. Technical cross-section, clean CAD style.
```

### Image 7: Detail View Of 02 Cap-Plunger

Purpose: clarify cap geometry.

Prompt:

```text
Create a detailed isolated CAD view of component 02, the cap-plunger inlet actuator. It has a flat circular top, a faceted polygonal bottle-cap-like skirt with broad rectangular side facets, a smooth cylindrical lower barrel, a rectangular side slot/window on the barrel, and a thin bottom sealing lip. It is not a gear and has no sharp gear teeth. Show a small ghosted outline of the base socket 01 below it to indicate how it seats. Include labels for top press surface, faceted grip skirt, barrel, side slot, sealing lip.
```

### Image 8: Detail View Of 06 Progress Window And 13 Channel

Purpose: fix the most ambiguous part.

Prompt:

```text
Create a detailed top close-up of the downstream progress area. Show downstream paper wick/channel 13 as a narrow oblique strip carrying colored liquid. Directly above it, centered and aligned, show transparent progress window 06 embedded in the base surface. The window has centered tick marks that read the liquid-front position along the channel. The tick marks must be inside the transparent window and aligned with the channel, not offset outside it. Show base recess around the window. Add labels: 13 downstream wick/progress channel, 06 transparent progress window, liquid front, scale ticks, flow direction arrow. Technical close-up, no detached ruler.
```

### Image 9: Detail View Of Reaction Well Stack

Purpose: clarify `03/04/12/15/16`.

Prompt:

```text
Create a detailed exploded and assembled close-up of the reaction well stack. Show 03 annular reaction well frame, 16 small transparent reaction-well cover disc, 15 gasket ring, 12 circular reaction paper disc with three biomarker zones labeled GLU, CRE, UA, and 04 electrode patch with five circular electrodes. Show how 16 compresses/seals the reaction stack with 15 but is not hinged. Show inlet from capillary channel 11 and outlet to downstream wick 13. The outlet should visibly connect to the progress channel. Technical CAD detail, labels and leader lines.
```

### Image 10: Functional Flow Diagram Overlay

Purpose: make the product logic unambiguous.

Prompt:

```text
Generate a clean top-view functional flow diagram overlaid on the cartridge. Use arrows and labels showing: 02 cap-plunger inlet -> 10 collection paper pad -> 11 capillary channel -> 03 reaction well -> 12 reaction paper and 04 electrodes, sealed by 15 gasket and observed/compressed by 16 clear cover disc -> 13 downstream wick -> 06 transparent progress window. Show 07 as electrical output path from 04 to front FPCB contacts. Show 05 as the large hinged transparent protective cover over the wet/paper region with clearance for 02 and 07. Keep the drawing technical and consistent with the cartridge geometry. Use color coding: blue for fluid path, gold for electrical path, gray for plastic structure, white for paper, transparent blue/gray for 05/06/16. Component labels 01-16.
```

### Image 11: Patent-Style Line Drawing With Numbered Callouts

Purpose: create a clean numbered reference similar to the original concept image.

Prompt:

```text
Create a black-and-white patent-style line drawing of the same diagnostic cartridge in isometric view. Use numbered callouts 01 to 16. The progress window 06 must be shown directly over downstream channel 13. The large hinged protective cover 05 must be shown as a transparent rectangular cover with hinge 08/09. The small reaction-well cover disc 16 must be shown as a separate local transparent disc over 03/12/04/15, not a hinged lid. The cap-plunger 02 must be faceted like a bottle cap, not gear-like. Include internal channel outlines visible through partial cutaway. Clean technical line art, no shading except simple hatching, no decorative background.
```

### Image 12: Manufacturing-Oriented Layout Sheet

Purpose: provide CAD modeling reference.

Prompt:

```text
Create a manufacturing-oriented layout sheet for a compact paper-based microfluidic electrochemical cartridge. Include top view, front view, right view, and small exploded layer stack. Show approximate dimensions and relative positions: rounded base 01, left inlet 02/10, capillary channel 11, right reaction well stack 03/04/12/15/16, downstream wick 13, transparent progress window 06 centered above 13, front FPCB contacts 07, large hinged transparent protective cover 05 with hinge bracket 08 and hinge pin 09. Use consistent component numbers 01-16. Technical CAD drawing style, white background, clear annotations.
```

### Image 13: Dual Cover Architecture Detail

Purpose: prevent confusion between the large hinged cover, progress window, and reaction-well clear cover.

Prompt:

```text
Create a technical close-up/exploded detail explaining the three transparent cover/window features of the cartridge. Show 05 as the large transparent hinged protective cover with rear hinge ears, hinge bracket 08, and hinge pin 09; it covers the wet paper region and has clearance openings for 02 cap-plunger and 07 FPCB contacts. Show 16 as a small fixed transparent circular reaction-well cover disc seated over 03/12/04/15, used for observation, sealing, and compression, with no hinge. Show 06 as a thin transparent progress window with scale ticks directly above downstream wick/channel 13, separate from 16 and not hinged. Use labels 05, 06, 08, 09, 13, 16, plus nearby 02, 03, 07 as context. Technical CAD detail, semi-transparent materials, clean annotations, no detached ruler, no second hinged reaction-well lid.
```

## 6. Universal Negative Prompt

Use this negative prompt for all images if the model supports it:

```text
Do not create a gear-shaped cap. Do not make 02 a cog, screw head, or toothed wheel. Do not place the progress scale away from the channel. Do not make 06 a detached ruler. Do not rotate 06 upright. Do not put 06 beside the wick; it must be directly above the downstream channel. Do not confuse 05, 06, and 16: 05 is the large hinged transparent protective cover, 06 is the progress window over channel 13, and 16 is the small fixed transparent reaction-well cover disc. Do not make 16 a second hinged lid. Do not cover or block 02 or 07 with the large cover. Do not make random disconnected strips. Do not let electrical contacts look like progress marks. Do not use sci-fi styling, decorative lighting, marketing background, fantasy materials, or ambiguous floating parts. Do not change the component numbering between views. Do not hide the fluid path. Do not omit the reaction well outlet. Do not make inconsistent geometry across different views.
```

## 7. Consistency Instructions For The Image Model

Ask the image model to keep all images consistent:

```text
All generated images must describe the same product, same component numbering 01-16, same relative layout, and same functional flow. Keep 05 as the large hinged transparent protective cover with hinge 08/09. Keep 06 directly above 13 in every view. Keep 16 as the small fixed clear reaction-well cover disc over 03/12/04/15. Keep 02 seated on the left inlet and accessible through cover clearance. Keep 03 on the right. Keep 07 at the front electrical interface and exposed through a cover notch. Keep the reaction outlet visibly connected to 13. Maintain consistent proportions and repeated geometry across all views.
```

## 8. Recommended Generation Strategy

Recommended order:

1. Generate Image 10 functional flow diagram first.
2. Generate Image 2 top orthographic view based on that flow.
3. Generate Image 6 section view to confirm layer stack.
4. Generate Image 8 close-up of `06/13` to fix the progress-window ambiguity.
5. Generate Image 13 dual cover architecture detail to lock the distinction between `05`, `06`, and `16`.
6. Generate Image 1 isometric product view.
7. Generate remaining side, exploded, and detail views using the same seed/style if possible.

Use image-to-image refinement if available:

- Provide the original reference image as style/layout reference.
- Provide the generated top-view functional diagram as a control reference for all later views.
- Use low creativity / high structure settings for orthographic and section views.
- Use higher detail settings only for final isometric render.

## 9. One-Sentence Core Prompt

If only one prompt can be submitted, use this:

```text
Design a consistent technical CAD-style multi-view concept for a compact paper-based microfluidic electrochemical diagnostic cartridge: a rounded base with left cap-plunger inlet, internal paper capillary channel to a right circular reaction well with electrode/reaction stack, gasket, and small fixed transparent reaction-well cover disc 16; a downstream wick channel leaving the reaction well; a transparent progress window 06 with centered scale ticks directly above that downstream channel; front FPCB contacts 07; and a large hinged transparent protective cover 05 with hinge bracket 08 and hinge pin 09, with clearances for 02 and 07. Label components 01-16, show top/side/exploded/section views, make 02 a faceted bottle-cap-like plunger not a gear, make 06 an embedded observation window over the channel not a detached ruler, and keep 16 distinct from the large hinged cover 05.

```
