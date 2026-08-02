# Reference Concept Assembly Layout

Assembly: `C:\Users\DELL\Desktop\科研电路项目\science_project\reference_concept_assembly\reference_concept_draggable_assembly.SLDASM`

Coordinate convention: base top face is treated as the layout plane. Dimensions are in meters in the API and approximately millimeters below.

## Components

- `01_base_fixed.SLDPRT`: fixed rounded base, 100 x 70 x 6 mm. Contains left plunger socket, right reaction socket, and front electronics window.
- `02_plunger_knurled_draggable.SLDPRT`: compact cap-plunger actuator with smooth lower barrel, bottom retaining lip, 20-sided faceted cap, and side window/notch marker. Inserted at x=-24 mm, y=6 mm, z=-6 mm, then mated so the lower lip seats at the `01` top/socket area and the barrel/cap remain above the base.
- `03_reaction_well_insert.SLDPRT`: circular annular reaction well. Inserted at x=24 mm, y=6 mm, z=-12 mm. Intended relation: well axis concentric with base right socket.
- `04_sensor_electrode_patch.SLDPRT`: five-electrode sensor patch inside the well: three working electrodes plus reference/counter pads.
- `05_lid_ring_open_draggable.SLDPRT`: open cover ring shown above/behind the well, with two hinge ears extending toward the hinge axis. Deliberately left floating so it can be dragged/rotated for the open-lid concept.
- `06_oblique_ruler_strip.SLDPRT`: downstream progress/readout window, not a decorative ruler. It is fixed flat on the top plane at approximately x=37 mm, y=3 mm, z=7 mm. Its 38-degree tick baseline is centered inside the window and overlays the downstream half of `13`, so the scale reads as part of the wick/progress path rather than a detached strip.
- `07_front_fpcb_contacts.SLDPRT`: front contact traces for FPCB/electronics interface.
- `08_hinge_base_bracket_fixed.SLDPRT`: two-post hinge support placed behind the reaction well and mated to the base top plane.
- `09_hinge_pin_fixed.SLDPRT`: fixed visual hinge axis/bar passing over the hinge support.

## Drag Behavior

The base is inserted fixed. The plunger is concentric with the base socket and its lower seating face is mated to the base top/socket area to prevent the previous wrong-height condition. The lid is intentionally unmated/floating so you can drag it freely near the hinge axis. The progress strip is fixed flat and colocated with the downstream wick path. FPCB contacts and hinge base are coincident with the base top plane. The hinge pin is fixed as a visual axis marker.

## Applied Mates

- Plunger barrel concentric with base left socket, with the current bottom seating face mated to the `01` top/socket area. This fixes the previous condition where the barrel hung below the base.
- Reaction well concentric with base right socket and coincident with the reaction recess.
- Sensor patch concentric with the reaction well and coincident with the base top plane.
- Progress strip fixed flat over the downstream half of `13`; no face mate is used because an earlier mate flipped it upright.
- FPCB contact strip coincident with the base top plane.
- Hinge base coincident with the base top plane.

## Suggested Next Mates

- If axial push behavior is needed later, replace the current plunger seating mate with a limit-distance mate along the same socket axis.
- Reaction well insert bottom face coincident with base top face; cylindrical face concentric with reaction socket.
- Sensor patch bottom face coincident with the well bottom.
- Add a true cylindrical hinge knuckle to the lid ears if you want SolidWorks to rotate the lid about the hinge pin instead of free dragging.
