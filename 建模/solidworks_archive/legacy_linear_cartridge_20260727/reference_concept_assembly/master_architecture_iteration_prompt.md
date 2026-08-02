# Master Architecture Iteration Prompt

## Input Reference

Use the supplied reference image as the primary visual source:

```text
D:\Downloads\concept_views_dimensions\dim_08_exploded_stack.png
```

The reference image is a good architectural starting point for a compact paper-based microfluidic electrochemical diagnostic cartridge. Preserve its overall elongated cartridge form, exploded assembly presentation, embedded paper-fluidic layers, front FPCB/gold-finger interface, transparent cover, reaction stack, and progress-window module.

Do not copy every number from the reference image blindly. The revised image must use one internally consistent geometry and must correct the topology errors listed below.

## Main Prompt

```text
Create a revised engineering-style exploded assembly reference sheet for a compact paper-based microfluidic electrochemical diagnostic cartridge. Use the supplied image dim_08_exploded_stack.png as the primary visual reference and preserve its elongated rounded-rectangle cartridge form, compact product proportions, exploded vertical stack, transparent hinged cover, embedded paper layers, front-edge FPCB/gold-finger connector, central electrochemical reaction well, and downstream progress-readout module.

The purpose of this image is to establish one master architecture for later CAD reconstruction. It must show both an assembled top-view or semi-isometric layout and a controlled exploded view of the same exact geometry. All views must describe the same product, with the same component positions, centerlines, dimensions, and numbering. Do not redesign the product between views.

Use final component numbering 01-16 exactly as follows:

01 Base housing with molded paper-fluidic grooves, sockets, recesses, and connector opening
02 Cap-plunger / inlet actuator
03 Primary electrochemical reaction-well frame
04 Five-electrode patch inside reaction well 03
05 Large transparent hinged protective cover
06 Transparent progress/readout window directly above downstream wick 13
07 Front FPCB / gold-finger electrical contacts
08 Hinge brackets or hinge knuckles
09 Hinge pin / hinge rod
10 Collection paper pad
11 Capillary paper channel
12 Reaction paper disc with biochemical working zones
13 Downstream wick / progress channel
14 Optional iontophoresis hydrogel pair; show only as an optional clearly separated item or omit if it distracts from the main cartridge
15 Compressible reaction gasket ring
16 Small fixed transparent reaction-well cover disc

MASTER GEOMETRY AND LAYOUT:

Use a rounded rectangular base housing 01 approximately 78.0 mm long x 38.0 mm wide, with corner radius approximately R4.0 mm. Use a slightly inset large cover 05 approximately 76.0 mm long x 36.0 mm wide. These dimensions are the nominal architectural baseline for this revision. All dimensions shown in the image must be mutually consistent with this baseline.

Arrange the functional path clearly along the long axis of the cartridge:

02 inlet actuator -> 10 collection pad -> 11 capillary channel -> 03 primary reaction well -> 13 downstream wick/progress channel -> 13B terminal absorbent or visible end zone under 06.

Place 02 at a separate inlet position on the left side of the cartridge. Place 10 immediately downstream of 02. Place 11 as a narrow, continuous capillary channel between 10 and the reaction-well inlet. Place 03 near the center of the base. Place 13 downstream of the reaction-well outlet and place 06 directly above the visible section of 13.

Do not place 02, 16, and 03 on the same physical axis. 02 is an inlet actuator and must remain spatially separate from the reaction-well cover 16 and the primary reaction well 03. The inlet flow must visibly travel from 02 through 10 and 11 before entering 03.

REACTION WELL:

Show one primary electrochemical reaction well, not two independent electrochemical wells. The main stack is coaxial and vertically aligned:

03 reaction-well frame
15 gasket ring
12 reaction paper disc
04 five-electrode patch
16 fixed transparent reaction-well cover disc

Use approximate dimensions: 03 outer diameter 18.0 mm, inner opening diameter 13.0 mm, frame height 2.4 mm; 12 reaction paper disc diameter 12.0 mm and thickness 0.3-0.5 mm; 04 electrode patch diameter 11.0 mm; 15 gasket outer diameter 17.0 mm, inner diameter 13.0 mm, thickness 0.5-0.8 mm; 16 transparent cover disc outer diameter approximately 15.8 mm and thickness 0.5-0.8 mm.

Show the inlet from 11 entering one side of 03 and a separate outlet leaving 03 toward 13. The outlet must be visibly connected to the downstream wick. Keep 04 inside the reaction well and show five electrodes: three working electrodes labelled GLU, CRE, and UA, one reference electrode, and one counter electrode.

The second circular feature visible downstream is not a second electrochemical reaction well. Define it as the terminal absorbent, wetting, timing, or color-readout zone 13B belonging to downstream wick 13. Do not add a second electrode patch or a second reaction-paper/gasket stack to 13B.

FLUIDIC LAYERS:

Show 10 as a collection pad near the left inlet. Show 11 as a narrow cellulose capillary strip or molded paper-channel insert, approximately 2.5 mm wide. Show 13 as a distinct downstream wick/progress channel, approximately 4.0 mm wide, with a visible length of approximately 22.0 mm under window 06. The flow path must be continuous and physically separate from the electrical traces.

Show 06 as a transparent elongated progress/readout window, approximately 34.0 mm long x 10.0 mm wide in the architectural baseline. It must be seated or retained in the base and centered directly above 13. The centerline of 06 must exactly coincide with the centerline of 13. Put the printed scale ticks on 06, aligned along the flow direction. Show a liquid-front, wetting-front, or color-change progression beneath the window. 06 is a fixed observation window, not a loose ruler and not a hinged lid.

ELECTRICAL INTERFACE:

Show conductive traces from the five electrodes in 04 to the front FPCB/gold-finger contact interface 07. Keep the electrical path physically separated from 10, 11, 12, and 13. Use six front contacts as the nominal example, with regular pitch and an exposed contact tail extending beyond the front edge of 01. Six contacts are acceptable for this concept; do not randomly change the contact count between views. Show 07 as a cartridge-side contact interface for an external reader PCB, not as a complete PCB mounted inside the cartridge.

COVER AND HINGE:

Show 05 as one large transparent hinged protective cover over the paper-fluidic region. It must have a circular or U-shaped clearance opening for the separate 02 cap-plunger and a front-edge clearance notch for the 07 connector. It must leave 06 visibly readable through a dedicated elongated window or transparent area. It may include local pressure ribs over paper layers, but it must not replace or merge with 16.

Show 08 as two base-side hinge brackets or knuckles and 09 as one hinge pin/rod along the rear edge. Keep the hinge axis parallel to the short width direction and fixed to the rear edge of 01. Make 05 a separate movable component. Make 16 a small fixed or press-fit clear disc over 03, not hinged and not part of 05.

EXPLODED ORDER:

In the exploded view, separate the parts enough to make their interfaces readable, while preserving their actual assembled X/Y positions. Show the following bottom-to-top or location-based relationships:

01 base housing at the bottom
10 collection pad in the left inlet region
11 capillary channel between 10 and 03
13 downstream wick in the right downstream region
04 electrode patch inside 03
12 reaction paper disc above 04
15 gasket ring above or around the reaction paper
16 small reaction-well clear cover above 15
03 reaction-well frame surrounding the stack
02 separate cap-plunger above its own left inlet socket, not above 03
06 transparent progress window above 13
05 large hinged cover above the complete wet region
08 and 09 at the rear hinge
07 at the front edge

Use exploded lines or centerlines to show which parts return to which recess or axis. Do not align unrelated parts into one misleading vertical stack.

DRAWING CONTENT:

Create one clean technical presentation sheet containing:

1. A semi-isometric assembled view with 05 either transparent closed or slightly opened.
2. A top-view layout showing the continuous fluid path and separate electrical path.
3. A controlled exploded view showing the 01-16 component hierarchy.
4. A small reaction-well detail showing 03/04/12/15/16.
5. A small 06/13 detail showing the window exactly above the downstream channel.
6. A small front-interface detail showing 07 contacts and trace routing.
7. A compact component legend with numbers 01-16.
8. A compact nominal dimension table using only the consistent values stated in this prompt.

Use a clean white engineering drawing background, black and dark gray CAD linework, restrained transparent blue for clear plastic, pale cellulose paper, dark conductive electrode ink, and gold for FPCB contacts. Use readable millimeter dimensions, centerlines, datum marks, section hatching where needed, and restrained color coding. The result should look like a coherent product-engineering reference sheet, not a marketing render.
```

## Universal Negative Prompt

```text
Do not generate an unrelated redesign. Do not change the elongated cartridge proportions between views. Do not make 02 coaxial with 03 or place 02 directly above 16. Do not omit the inlet path 02 -> 10 -> 11 -> 03. Do not leave the reaction-well outlet disconnected from 13. Do not call the downstream circular 13B zone a second electrochemical reaction well. Do not add a second electrode stack unless explicitly requested. Do not confuse 05, 06, and 16. Do not make 06 a detached ruler, a loose insert, or a hinged lid. Do not place 06 away from 13; its centerline must coincide with 13. Do not make 16 a large hinged cover. Do not make 05 a small circular lid. Do not block 02 or 07 with 05. Do not mislabel 07 as an outlet wick or 13 as an electrical contact. Do not put a complete PCB inside the disposable cartridge; show only the cartridge-side FPCB/gold-finger interface 07. Do not make 02 gear-like, toothed like a gear, or shaped like an ordinary screw. Do not invent different overall dimensions in different views. Do not show 68 mm in one view and 78 mm in another. Do not show 12 mm, 19.5 mm, and 22.9 mm as competing closed heights. Do not create disconnected paper layers, impossible overlaps, floating components, random duplicated parts, or unreadable labels. Do not use artistic perspective to hide interfaces or dimensions.
```

## Fixed Constraints For This Iteration

Use these values as the nominal baseline for the revised image:

```text
01 base: 78.0 mm x 38.0 mm
01 corner radius: R4.0 mm
05 cover: 76.0 mm x 36.0 mm
03 reaction-well frame: OD 18.0 mm, ID 13.0 mm, height 2.4 mm
12 reaction paper disc: OD 12.0 mm, thickness 0.3-0.5 mm
04 electrode patch: OD 11.0 mm
15 gasket: OD 17.0 mm, ID 13.0 mm, thickness 0.5-0.8 mm
16 cover disc: OD approximately 15.8 mm, thickness 0.5-0.8 mm
11 capillary channel width: approximately 2.5 mm
13 downstream channel width: approximately 4.0 mm
06 progress window: approximately 34.0 mm x 10.0 mm
13 visible length under 06: approximately 22.0 mm
07 nominal contact count: 6
07 contact pitch: approximately 1.5-2.0 mm
05 transparent cover thickness: approximately 1.0 mm
```

Do not add dimensions for values that are not defined above unless they are clearly marked as provisional or reference-only.

## Acceptance Checklist Before Using The New Image

The generated image is acceptable as the new master reference only if all of the following are true:

- `01` has one stable overall proportion and one stable dimension set.
- `02` is visibly separate from `03/16` and has its own inlet socket.
- `02 -> 10 -> 11 -> 03 -> 13` is a continuous fluid path.
- `03` has one primary reaction/electrode stack.
- The downstream circle is clearly a `13B` absorbent/readout zone, not a second electrochemical well.
- `06` is directly above `13` and has aligned scale ticks.
- `04` traces visibly route to `07`.
- `07` remains on the external front edge and is available for an external reader PCB.
- `05` is the only large hinged cover.
- `16` is a separate small fixed transparent disc over `03`.
- `08/09` are consistently represented as the hinge system.
- The exploded view preserves actual assembled X/Y positions.
- No view introduces a new component, new axis, or different overall dimension.
- All labels 01-16 are readable and semantically correct.

## Generation Instruction

Use the original `dim_08_exploded_stack.png` together with the Main Prompt and Negative Prompt. Ask the image model to treat the supplied image as the visual architecture source and the written constraints as the correction authority. The output should be a corrected master reference, not an independent redesign.
