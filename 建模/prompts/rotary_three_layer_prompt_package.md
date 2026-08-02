# Rotary Three-Layer ROS/pH Device Prompt Package

## 0. Purpose

This prompt package defines a new product architecture based on the four newly supplied PPT reference images. It is a replacement architecture for the previous elongated linear cartridge concept.

The new target is a three-layer rotary sample-processing and ROS/pH hardware-integration device with:

- A rotating upper sample-processing and observation layer.
- A second quantitative sample-collection layer.
- A fixed lower hardware-detection layer containing PCB electronics and disposable-electrode interfaces.
- Approximately 120-degree rotary indexing between functional positions.
- ROS quantitative collection, pH raw-sample collection, and an exhaust terminal.
- Internal potentiostat/AFE, MCU, power, and battery hardware.
- Replaceable ROS and pH disposable electrodes inserted from the rear or underside.

This package must not reuse the previous linear cartridge architecture containing `02` cap-plunger, `03` reaction well, `06` progress window, `07` right-end FPCB, `13` downstream wick, or `16` reaction-well cover. Those components belong to the legacy concept and are not part of this new design unless explicitly reintroduced by the user.

## 1. Reference Images To Attach

Attach only these four images to the first image-generation request:

```text
C:\Users\DELL\Desktop\科研电路项目\PPT\01.png
C:\Users\DELL\Desktop\科研电路项目\PPT\02.png
C:\Users\DELL\Desktop\科研电路项目\PPT\03.png
C:\Users\DELL\Desktop\科研电路项目\PPT\04.png
```

Do not attach the previous linear-cartridge images or the old master-authority sheets in the first generation round. In particular, do not attach:

```text
D:\Downloads\concept_views_dimensions\*
C:\Users\DELL\Desktop\科研电路项目\science_project\reference_concept_assembly\master_authority_sheet_v4_final.png
```

Those images describe a different product architecture and may cause the model to reintroduce obsolete parts and layouts.

## 2. Reference Authority Hierarchy

Do not average the four PPT images. Each image has a defined responsibility.

### Authority A: `PPT/01.png`

Use it as the primary reference for the first layer:

- Outer circular or rounded circular first-layer form.
- Replaceable sample bag.
- Fixed sample-bag slot.
- Sliding clamp that adjusts the sample-bag internal volume.
- 0-10 mL volume scale.
- Large transparent observation window.
- Small supplement-liquid window.
- Sample outlet slit.
- Arc-shaped main fluid path.
- ROS zone, pH zone, and exhaust terminal.
- Flow direction from ROS zone to pH zone to exhaust.

### Authority B: `PPT/02.png`

Use it as the primary reference for the second layer:

- ROS quantitative collection chamber.
- pH raw-sample collection slot.
- Exhaust-terminal matching hole.
- Fixed-volume ROS collection concept.
- Collection of undiluted sample for pH measurement.
- Overflow or exhaust guidance where indicated.
- Layer-to-layer correspondence with the first-layer openings.

### Authority C: `PPT/03.png`

Use it as the primary reference for kinematic states and layer correspondence:

- Initial alignment position.
- Approximately 120-degree rotation to the observation/supplement position.
- Further approximately 120-degree rotation to the electrode-detection position.
- Correspondence among first-layer windows, second-layer sample chambers, and third-layer electrode ports.
- State-based operation rather than continuous arbitrary rotation.

The working mechanical assumption for this concept is:

```text
L3 hardware layer is fixed.
L2 sample-collection layer is treated as fixed unless the final requirement says otherwise.
L1 upper sample-processing/observation layer rotates relative to the lower layers.
Nominal indexed states are P1 = 0 degrees, P2 = 120 degrees, P3 = 240 degrees.
```

This is a provisional mechanical assumption based on the PPT sequence. If the actual device rotates L1 and L2 together, or rotates a different layer, the image must be revised before CAD construction. Do not silently change the assumed mechanism between images.

### Authority D: `PPT/04.png`

Use it as the primary reference for the third hardware layer:

- Central PCB and electronic acquisition area.
- Potentiostat/AFE.
- MCU.
- Power module and battery.
- ROS electrode mounting port.
- pH electrode mounting port.
- Rear or underside loading of disposable electrodes.
- Contact-type electrical connection from disposable electrodes to the central PCB.
- Removable or openable rear cover where shown.

The complete PCB is part of the reusable lower hardware unit in this new architecture. Do not replace it with an external right-end FPCB connector from the legacy design.

## 3. Final Working Component Vocabulary

Do not use the old `01-16` linear-cartridge component numbers. Use layer-based names so that the three-layer architecture remains unambiguous.

### Layer L1: Rotary Sample-Processing And Observation Layer

```text
L1-01 Rotary upper housing / first-layer plate
L1-02 Replaceable sample bag
L1-03 Fixed sample-bag receiving slot
L1-04 Sliding clamp / volume-adjustment member
L1-05 Large transparent observation window
L1-06 Small supplement-liquid window
L1-07 0-10 mL volume scale
L1-08 Sample outlet slit
L1-09 Arc-shaped main fluid channel
L1-10 ROS region / near-end functional zone
L1-11 pH region / far-end functional zone
L1-12 Exhaust terminal / air outlet
L1-13 Central rotary hub or rotary datum
L1-14 L1 positioning stop or locking feature
```

### Layer L2: Quantitative Sample-Collection Layer

```text
L2-01 Second-layer collection plate
L2-02 ROS quantitative collection chamber
L2-03 ROS overflow or flow-control feature
L2-04 pH raw-sample collection slot
L2-05 Exhaust-terminal matching hole
L2-06 Air/vent passage
L2-07 Layer-2 sealing gasket or sealing land
L2-08 Layer-2 alignment features
L2-09 L2 rotary or fixed datum interface
```

### Layer L3: Fixed Hardware-Detection Layer

```text
L3-01 Fixed lower hardware housing
L3-02 PCB mounting pocket
L3-03 Potentiostat / AFE module
L3-04 MCU module
L3-05 Power module / battery compartment
L3-06 ROS disposable-electrode mounting port
L3-07 pH disposable-electrode mounting port
L3-08 ROS electrode contact set
L3-09 pH electrode contact set
L3-10 Rear or underside disposable-electrode loading cover
L3-11 PCB standoffs / fasteners
L3-12 Fixed-layer sealing and support surfaces
```

### System-Level Functional Items

```text
SYS-01 Central rotation axis
SYS-02 P1 indexed position: initial alignment
SYS-03 P2 indexed position: observation/supplement alignment
SYS-04 P3 indexed position: ROS/pH electrode alignment
SYS-05 Rotary stop / detent system
SYS-06 Interlayer gasket or sealing interface
SYS-07 ROS disposable electrode
SYS-08 pH disposable electrode
SYS-09 External service access / rear cover
```

These names are conceptual identifiers. They are not final manufacturing part numbers until dimensions, materials, and layer-motion responsibilities are confirmed.

## 4. Functional Architecture To Preserve

The first layer carries the main sample-processing path:

```text
Replaceable sample bag
    -> sample outlet slit
    -> ROS region
    -> pH region
    -> exhaust terminal
```

The second layer receives and controls sample collection:

```text
ROS region
    -> fixed-volume ROS quantitative collection chamber

pH region
    -> pH raw-sample collection slot

Exhaust terminal
    -> exhaust matching hole / vent termination
```

The third layer performs hardware detection:

```text
ROS collection zone
    -> ROS disposable electrode
    -> ROS contact set
    -> potentiostat/AFE/MCU

pH collection zone
    -> pH disposable electrode
    -> pH contact set
    -> potentiostat/AFE/MCU
```

Do not convert ROS and pH into the old five-electrode single reaction patch. They are two separate functional detection channels in this new concept.

## 5. Rotary State Definition

Use the following working state table consistently in every generated image.

### Position P1: Initial Alignment

```text
Angle: 0 degrees nominal
L1 and L2 initial openings are aligned.
Three main correspondence features are visible:
- ROS transfer/collection alignment.
- pH transfer/collection alignment.
- Exhaust/vent alignment.
The sample-processing path is ready for the initial transfer or collection step.
```

### Position P2: Observation And Supplement Alignment

```text
Angle: approximately 120 degrees from P1
L1 large transparent observation window aligns with the corresponding L2 ROS collection chamber.
L1 small supplement-liquid window aligns with the corresponding L2 small window or supplement opening.
The user can observe the collection state and add PBS/reagent if required.
Do not show arbitrary partial alignment; the relevant windows must be centered over their corresponding lower features.
```

### Position P3: Hardware Detection Alignment

```text
Angle: approximately 240 degrees from P1, or approximately 120 degrees after P2
L2 ROS collection zone aligns with L3 ROS electrode mounting port.
L2 pH raw-sample collection zone aligns with L3 pH electrode mounting port.
Disposable ROS and pH electrodes are installed from the rear or underside.
The fixed PCB receives both signals through contact-type connections.
```

Do not depict P1, P2, and P3 as three unrelated products. They must be the same concentric three-layer device shown at different indexed angular states.

## 6. Dimension Policy

The four supplied PPT images do not provide a reliable complete engineering dimension set. Do not invent false precision.

Known or provisional information:

```text
Nominal indexed rotation: approximately 120 degrees
Volume scale shown: 0-10 mL
Three main functional correspondence regions: ROS, pH, exhaust
Two detection electrode regions: ROS and pH
```

All other dimensions must be marked as one of:

```text
TBD
PROVISIONAL
NTS (not to scale)
REFERENCE ONLY
```

Do not generate invented exact values such as:

```text
outer diameter = 68 mm
layer thickness = 6 mm
PCB = 42 x 20 mm
O-ring = 18 mm
```

unless the user later supplies or approves those values.

When generating engineering-style images, use clear placeholders for unknown dimensions and provide a separate `TBD` table. Preserve relative proportions from the PPT without pretending that the proportions are measured manufacturing dimensions.

## 7. Global Visual Requirements

Use a clean technical CAD reference-sheet style:

- White background.
- Black or dark-gray CAD linework.
- Blue arrows for fluid movement.
- Purple or green for ROS/pH functional zones where useful.
- Gold or copper for electrical contacts.
- Transparent pale-blue windows.
- Light gray or translucent layers for sectioned plates.
- Hatching in section views.
- Clear layer labels: `L1`, `L2`, `L3`.
- Clear state labels: `P1`, `P2`, `P3`.
- No marketing render.
- No unrelated linear cartridge.
- No old `01-16` labels.
- No right-end FPCB tail.
- No cap-plunger.
- No single circular electrochemical reaction well.
- No long downstream wick/progress ruler.

## 8. Image Generation Sequence

Generate the following images in this order. Do not generate later component-detail images until the preceding architecture image has been reviewed and approved.

---

# IMAGE 01: Master Three-Layer Rotary Architecture Sheet

## Purpose

Establish the new overall product architecture and layer hierarchy.

## Prompt

```text
Using the four attached PPT reference images as functional sources, create one coherent engineering-style master architecture sheet for a three-layer rotary ROS/pH sample-processing and hardware-detection device. Do not reuse the previous elongated linear cartridge concept.

Show one concentric circular or rounded-circular product with three stacked layers:
L1 rotating upper sample-processing and observation layer, L2 quantitative sample-collection layer, and L3 fixed lower hardware-detection layer. Show the common central rotation axis SYS-01. Show L1 with a replaceable sample bag, fixed bag slot, sliding clamp, 0-10 mL volume scale, large transparent observation window, small supplement-liquid window, sample outlet slit, and an arc-shaped main path from ROS zone to pH zone to exhaust terminal. Show L2 with a ROS quantitative collection chamber, pH raw-sample collection slot, and exhaust-terminal matching hole. Show L3 with a PCB region, potentiostat/AFE, MCU, power/battery region, ROS disposable-electrode port, and pH disposable-electrode port.

Create four synchronized views on one sheet: an assembled transparent isometric view, a top view of L1, an exploded three-layer view, and a longitudinal section through the center axis. The three views must use the same geometry and the same central axis.

Use layer labels L1, L2, L3 and functional labels ROS, pH, EXHAUST, PCB, ROS ELECTRODE, and pH ELECTRODE. Show the sample flow as: replaceable sample bag -> ROS zone -> pH zone -> exhaust terminal. Show two separate detection channels: ROS collection chamber -> ROS electrode and pH raw-sample slot -> pH electrode. Show approximately 120-degree indexed rotation as a functional annotation, but mark all unprovided dimensions as TBD or NTS.

The visual hierarchy must make clear that the PCB belongs inside the reusable fixed L3 hardware layer, while the ROS and pH electrodes are replaceable disposable elements loaded from the rear or underside. Use technical linework, transparent plastics, section hatching, restrained color coding, and a compact legend. Do not add legacy components from the old linear cartridge.
```

## Acceptance Criteria

- Three layers are clearly separable.
- L1, L2, and L3 are concentric.
- L3 is visibly the hardware/PCB layer.
- ROS and pH are distinct zones.
- The flow ends at an exhaust terminal.
- There is no old right-end FPCB.
- There is no old cap-plunger or reaction-well stack.

---

# IMAGE 02: Three Rotary Positions And Alignment Map

## Purpose

Define the kinematic states before generating detailed parts.

## Prompt

```text
Using the four attached PPT reference images, create a precise technical alignment-state sheet for the same concentric three-layer rotary device. Show three top-view states of the identical geometry side by side: P1 initial alignment at 0 degrees, P2 observation/supplement alignment after approximately 120 degrees rotation, and P3 ROS/pH electrode alignment after another approximately 120 degrees rotation.

Keep L3 fixed in all states. Treat L1 as the rotating upper sample-processing layer relative to the lower layers. Treat L2 as fixed for this provisional architecture unless the source explicitly requires otherwise. Show the common center axis and the same outer boundary in all states.

P1 must show the initial three-feature alignment among ROS transfer/collection, pH transfer/collection, and exhaust/vent. P2 must show the large L1 transparent observation window centered over the corresponding L2 ROS quantitative collection chamber and the small L1 supplement window centered over the corresponding L2 supplement opening. P3 must show the L2 ROS collection zone aligned with the L3 ROS electrode port and the L2 pH raw-sample collection zone aligned with the L3 pH electrode port. Show disposable ROS and pH electrodes inserted from the rear or underside in P3.

Use dashed centerlines, angular arrows, alignment crosshairs, and explicit state labels P1, P2, P3. Show approximately 120 degrees between adjacent states. Do not change the geometry, scale, or component count between states. Do not add independent holes or features that are not part of the same concentric layers. Unknown dimensions must be marked TBD, not invented.
```

## Acceptance Criteria

- P1/P2/P3 are the same device at different angular states.
- The center axis remains fixed.
- The alignment targets are explicit.
- ROS and pH do not swap positions.
- Exhaust is not treated as a detection electrode.
- Rotation is indexed, not free-floating.

---

# IMAGE 03: L1 First-Layer Detailed Reference

## Purpose

Define the rotating upper sample-processing and observation layer.

## Prompt

```text
Create a detailed CAD-style reference sheet for L1, the rotating upper sample-processing and observation layer of the supplied three-layer ROS/pH device. Use PPT/01.png as the primary reference and preserve its circular or rounded-circular outer form, replaceable sample bag, fixed sample-bag slot, sliding clamp, 0-10 mL scale, large transparent observation window, small supplement-liquid window, sample outlet slit, and arc-shaped internal path.

Show top, underside, and section views of L1. Label L1-01 through L1-14 where visible. Show the sample bag as a replaceable soft pouch seated in L1-03, not as a permanent molded cavity. Show L1-04 as a sliding clamp that changes the effective sample-bag volume. Show the volume scale along the bag/clamp travel direction and label the scale 0 to 10 mL without inventing calibration dimensions.

Show the fluid path clearly: sample bag -> sample outlet slit -> ROS zone -> pH zone -> exhaust terminal. Keep ROS as the near-end functional region and pH as the far-end functional region according to the PPT. Show the large transparent observation window above the corresponding second-layer ROS collection chamber and the small supplement-liquid window above its corresponding lower opening. Show the central rotary datum and the L1 indexing/locking features.

Use section hatching to show the bag, clamp, window thickness, channel walls, and rotary support. Mark dimensions that are not supplied as TBD or NTS. Do not introduce the old linear cap-plunger, collection pad, long capillary strip, reaction well, or progress ruler.
```

## Required Detail Callouts

```text
sample bag insertion direction
clamp travel direction
sample outlet slit
ROS zone
pH zone
exhaust terminal
large observation window
small supplement window
central rotary datum
indexing feature
```

---

# IMAGE 04: L2 Quantitative Collection Layer Detailed Reference

## Purpose

Define the second-layer sample-collection geometry.

## Prompt

```text
Create a detailed CAD-style top, underside, and section reference sheet for L2, the second quantitative sample-collection layer of the supplied rotary ROS/pH device. Use PPT/02.png as the primary reference. Show one concentric L2 plate with a ROS quantitative collection chamber, a pH raw-sample collection slot, and an exhaust-terminal matching hole. Show the correspondence to the three L1 functional regions without changing their identities.

Define the ROS chamber as a fixed-volume collection cavity with an overflow or flow-control feature where appropriate. Define the pH region as a collection slot for undiluted raw sample after the ROS collection step. Define the exhaust feature as an air/vent termination, not as a liquid detection chamber.

Show the top view, underside view, and a radial section through ROS, pH, and exhaust. Show L2-01 through L2-09 labels. Include provisional callouts for cavity depth, slot width, vent diameter, overflow height, and center positions, but write TBD wherever no dimension is supplied. Show sealing lands or gasket regions at the L1/L2 interface. Show alignment centerlines and the central rotary datum.

Do not add a paper wick, a five-electrode reaction well, a right-end FPCB connector, or a linear downstream progress window. The L2 ROS and pH features must be separate fluidic functions.
```

---

# IMAGE 05: L1/L2 Interface, Sealing, And Fluidic Section

## Purpose

Resolve the most important engineering ambiguity: how the rotating layers transfer and seal liquid.

## Prompt

```text
Create a detailed radial and longitudinal section drawing of the L1/L2 interface in the supplied three-layer rotary ROS/pH device. Show L1 rotating above L2 around the central rotary axis. Show the aligned and non-aligned states schematically without changing the layer geometry.

Show the sample path from L1 sample outlet through the ROS transfer opening, into the L2 fixed-volume ROS collection chamber, then toward the pH raw-sample collection slot, and finally to the exhaust terminal. Show the air path separately from the liquid path. Use blue for liquid and gray dashed lines for air.

Show possible sealing architecture as clearly identified alternatives or provisional features: annular gasket, sealing land, O-ring groove, compression face, capillary barrier, overflow stop, and vent passage. Do not silently choose a final seal design when the PPT does not specify it. Mark unknown seal dimensions and compression as TBD.

Show the three indexed states P1/P2/P3 in a small inset, with the same center axis and the same sealing stack. Make clear that rotation must not create an unintended leak path between ROS, pH, and exhaust. Use engineering section hatching and clean callouts.
```

## Required Engineering Notes

```text
liquid path
air path
rotary interface
sealing surface
compression direction
overflow control
vent path
cross-contamination barrier
TBD seal material
TBD seal compression
```

---

# IMAGE 06: L3 PCB And Hardware Integration Layer

## Purpose

Define the fixed reusable hardware layer.

## Prompt

```text
Create a detailed CAD-style hardware-integration reference sheet for L3, the fixed lower layer of the supplied rotary ROS/pH device. Use PPT/04.png as the primary reference. Show the fixed circular or rounded-circular L3 housing with a central PCB pocket and clearly separated regions for potentiostat/AFE, MCU, power module, and battery.

Show two distinct disposable-electrode mounting ports: one ROS electrode port and one pH electrode port. Show the electrodes loading from the rear or underside through guided slots and making contact with the central PCB through contact-type connectors. Show the rear or underside cover that can be opened to install the disposable electrodes.

Include top view, rear/underside view, exploded PCB view, and section through one electrode port. Label L3-01 through L3-12. Show provisional PCB outline, standoff positions, connector envelopes, battery keep-out, electrode insertion depth, contact stack, and cover clearance. Mark every unprovided dimension as TBD or NTS.

Do not show a complete external reader PCB. In this new architecture, the PCB is integrated in the reusable L3 hardware layer. Do not attach a right-end gold-finger tail from the legacy cartridge.
```

---

# IMAGE 07: Disposable ROS/pH Electrode Interface

## Purpose

Define the replaceable electrode and electrical contact geometry.

## Prompt

```text
Create a detailed technical interface drawing for the two disposable electrodes in the rotary ROS/pH device. Show a ROS disposable electrode and a pH disposable electrode as separate parts with separate insertion ports in L3. Include front, side, rear-insertion, and contact-section views.

Show the electrode carrier, active sensing area, insertion key, guide rails, insertion stop, contact pads, contact spring or elastomer interface, sealing region, and removal direction. Show the ROS and pH electrodes clearly separated and impossible to swap by mistake. Use an asymmetric keying feature or different port geometry for each electrode if consistent with the PPT concept.

Show the electrical paths from each electrode to the PCB's potentiostat/AFE region. Keep the electrode wet interface separate from the dry PCB contact region. Mark contact pitch, insertion depth, carrier thickness, wet/dry boundary, and sealing dimensions as TBD unless supplied by the user.

Do not merge the two electrodes into one five-electrode patch. Do not reintroduce the old 04 electrode disc or 07 external FPCB connector.
```

---

# IMAGE 08: Rotary Axis, Indexing, Stops, And Locking Mechanism

## Purpose

Define how P1/P2/P3 are physically achieved.

## Prompt

```text
Create a mechanical CAD reference sheet for the central rotary axis and indexed positioning mechanism of the supplied three-layer ROS/pH device. Show L1 rotating relative to the fixed lower structure around SYS-01. Show nominal positions P1 at 0 degrees, P2 at approximately 120 degrees, and P3 at approximately 240 degrees.

Include a central shaft or hub, axial retention, radial guidance, thrust surface, rotary stop, detent or indexing pin, three position pockets or notches, grip/access feature, and a clear indication of rotation direction. Show a section through the central hub and a top view of the three indexed positions.

Do not invent a final mechanism if the PPT does not specify one. Present the locking features as provisional alternatives labelled OPTION A, OPTION B, or TBD. Show the required functional result: the device must stop and repeatably locate at P1, P2, and P3. Mark shaft diameter, axial clearance, radial clearance, stop depth, and detent force as TBD.

Avoid decorative clock-like rotation. This is a controlled mechanical indexing mechanism for fluidic alignment and electrode alignment.
```

---

# IMAGE 09: Full Fluidic And Detection Section

## Purpose

Show the complete product workflow in one section.

## Prompt

```text
Create a complete technical longitudinal and radial section of the supplied three-layer rotary ROS/pH device. Show the three layers L1, L2, and L3 in their operating stack and show the fluid/electrical sequence.

Fluid sequence:
replaceable sample bag -> sample outlet slit -> L1 ROS region -> L2 ROS quantitative chamber -> L1/L2 pH transfer region -> L2 pH raw-sample collection slot -> exhaust terminal.

Detection sequence:
ROS collection chamber -> ROS disposable electrode -> ROS contact -> potentiostat/AFE/MCU.
pH raw-sample collection slot -> pH disposable electrode -> pH contact -> potentiostat/AFE/MCU.

Show liquid paths in blue, air/vent paths in gray dashed lines, electrical paths in gold, and sealing boundaries in black sectioned layers. Show the PCB inside L3 and show a dry barrier between wet sample regions and electronic components. Show the relevant layer alignment in P1, P2, and P3 as small insets.

Use engineering section hatching and no invented numerical dimensions. Mark unknowns TBD. Do not depict the previous linear cartridge, external FPCB, cap-plunger, single reaction well, or progress wick.
```

---

# IMAGE 10: Master Exploded Assembly And Provisional Parts Table

## Purpose

Produce the first complete exploded reference after the architecture is approved.

## Prompt

```text
Create a controlled exploded engineering assembly sheet for the same three-layer rotary ROS/pH device. Preserve the exact concentric X/Y geometry of the assembled product and separate components mainly along the Z direction. Do not align unrelated parts into a false common vertical axis.

Explode the assembly in this order:
1. L1-01 rotary upper housing.
2. L1-02 replaceable sample bag.
3. L1-04 sliding clamp.
4. L1-05 large observation window.
5. L1-06 small supplement window.
6. L1-07 volume scale.
7. L1-09 arc-shaped fluid path features.
8. L2-01 collection plate.
9. L2-02 ROS quantitative chamber.
10. L2-04 pH raw-sample slot.
11. L2-05 exhaust matching hole.
12. L2-07 sealing gasket or sealing lands.
13. L3-01 fixed hardware housing.
14. L3-02 PCB.
15. L3-03 potentiostat/AFE.
16. L3-04 MCU.
17. L3-05 power/battery module.
18. L3-06 ROS electrode port and SYS-07 ROS disposable electrode.
19. L3-07 pH electrode port and SYS-08 pH disposable electrode.
20. L3-10 rear/underside electrode-loading cover.
21. SYS-01 central rotary axis and SYS-05 indexing mechanism.

Include a provisional parts table with columns: ID, component name, layer, function, material TBD, thickness TBD, and manufacturing process TBD. Use the new L1/L2/L3 vocabulary. Do not use legacy 01-16 labels.
```

## 9. Universal Negative Prompt

Use this negative prompt for all images in this package:

```text
Do not use the previous elongated 68 x 42 mm linear cartridge. Do not use old component numbers 01-16. Do not add a cap-plunger inlet, single central reaction well, five-electrode circular patch, long downstream wick, progress ruler, right-end FPCB tail, or external reader connector. Do not make the device a flat rectangular cartridge. Do not place the complete PCB outside the product; the new L3 reusable hardware layer contains the PCB. Do not merge ROS and pH into one sensing region. Do not treat the exhaust hole as an electrode or liquid sensor. Do not change the central rotation axis between views. Do not change the layer count. Do not change the P1/P2/P3 order. Do not change approximately 120-degree rotation into arbitrary free rotation. Do not invent exact manufacturing dimensions when the PPT provides none. Use TBD, provisional, or NTS for unknown dimensions. Do not make the sample bag a permanent molded cavity. Do not omit the sliding clamp. Do not omit the ROS quantitative chamber, pH raw-sample slot, or exhaust terminal. Do not omit the two separate disposable electrode ports. Do not allow wet sample paths to enter the PCB compartment without a sealing boundary. Do not show disconnected fluid arrows, impossible layer intersections, duplicated windows, duplicated electrodes, random holes, or unrelated component substitutions. Do not generate a marketing illustration or a generic medical device. Keep all views as the same device and the same geometry.
```

## 10. Cross-View Consistency Checklist

Approve the new master architecture only if all of the following are true:

- L1, L2, and L3 are present and clearly separated.
- The three layers share one central rotation axis.
- L1 is the rotating upper sample-processing layer in the provisional mechanism.
- L3 remains fixed and contains the PCB/hardware.
- P1, P2, and P3 are three angular states of the same geometry.
- The nominal state changes are approximately 0°, 120°, and 240°.
- P1 shows ROS, pH, and exhaust correspondence.
- P2 shows observation-window and supplement-window alignment.
- P3 shows ROS and pH alignment to their respective disposable electrodes.
- The sample bag is replaceable and held by a sliding clamp.
- The scale is shown as 0-10 mL without fake manufacturing dimensions.
- The fluid path is ROS -> pH -> exhaust.
- ROS and pH collection functions remain distinct.
- The exhaust feature is a vent/termination, not a sensor.
- The PCB is inside L3.
- ROS and pH electrodes are separate, replaceable, and keyed or otherwise non-swappable.
- Wet regions and PCB regions are separated by a clear seal/dry boundary.
- All unknown dimensions are marked TBD, provisional, or NTS.
- No legacy linear-cartridge component has reappeared.

## 11. Recommended Review Order

Review generated images in this order:

```text
1. IMAGE 01: Master three-layer architecture
2. IMAGE 02: P1/P2/P3 alignment map
3. IMAGE 05: L1/L2 sealing and fluidic section
4. IMAGE 06: L3 PCB hardware integration
5. IMAGE 08: rotary axis and indexing mechanism
6. IMAGE 03: L1 detail
7. IMAGE 04: L2 detail
8. IMAGE 07: electrode interface
9. IMAGE 09: full workflow section
10. IMAGE 10: exploded assembly and parts table
```

Do not generate or approve detailed part dimensions before IMAGE 01, IMAGE 02, and IMAGE 05 are accepted.

## 12. Engineering Handoff Rule

After the master architecture and alignment-state images are approved, convert them into one manually controlled engineering specification before SolidWorks modeling:

```text
rotary_three_layer_master_spec.md
```

That specification must define:

```text
outer envelope
layer diameters
layer thicknesses
central axis
P1/P2/P3 angles
hole and chamber center positions
seal locations
ROS chamber volume
pH collection volume
exhaust path
PCB envelope
battery envelope
electrode port dimensions
rotation stop and detent geometry
material assumptions
manufacturing process
clearances and tolerances
```

The generated images are visual and topological references. The manually approved specification is the numeric authority. SolidWorks should be generated from the specification, not from pixels or unverified image-model dimensions.
