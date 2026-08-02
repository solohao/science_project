# Rotary Three-Layer ROS/pH Concept

This is the active concept workspace for the new PPT-driven architecture.

## Active Architecture

- L1: rotating sample-processing and observation layer.
- L2: quantitative sample-collection layer.
- L3: fixed hardware-detection layer with PCB, potentiostat/AFE, MCU, power, and battery.
- Nominal indexed states: P1 = 0 degrees, P2 = approximately 120 degrees, P3 = approximately 240 degrees.
- Fluid functions: ROS collection, pH raw-sample collection, and exhaust/vent termination.
- Disposable elements: ROS and pH electrodes loaded from the rear or underside.

## Authority Inputs

Attach these PPT images for the first visual-generation round:

```text
C:\Users\DELL\Desktop\科研电路项目\PPT\01.png
C:\Users\DELL\Desktop\科研电路项目\PPT\02.png
C:\Users\DELL\Desktop\科研电路项目\PPT\03.png
C:\Users\DELL\Desktop\科研电路项目\PPT\04.png
```

The active prompt package is:

```text
rotary_three_layer_prompt_package.md
```

## Current Status

The PPT images define the architecture and functional sequence, but they do not define a complete engineering dimension set. Do not start detailed SolidWorks modeling until the following are confirmed:

- Which layer rotates relative to which layer.
- Outer diameter and layer thicknesses.
- Central shaft and indexing mechanism.
- P1/P2/P3 hole and window center positions.
- L1/L2 sealing architecture.
- ROS chamber and pH slot volumes.
- PCB envelope, battery envelope, and electrode contact geometry.

Use `TBD`, `PROVISIONAL`, or `NTS` for unspecified values in generated images.

## Legacy Scheme

The previous elongated 01-16 linear cartridge has been moved out of the active workspace to:

```text
C:\Users\DELL\Desktop\科研电路项目\science_project\solidworks_archive\legacy_linear_cartridge_20260727\reference_concept_assembly
```

Its build scripts are archived under:

```text
C:\Users\DELL\Desktop\科研电路项目\mcp-server-solidworks\scripts\legacy_linear_cartridge
```

Do not use those files as the new architecture source. They are retained only for history and reusable automation patterns.

## Next CAD Milestone

Build only a simplified three-layer rotary skeleton first:

1. L1, L2, and L3 concentric bodies.
2. Central rotary axis.
3. P1/P2/P3 indexed angular positions.
4. ROS, pH, and exhaust alignment features.
5. L3 PCB and two electrode-port envelopes.
6. Preliminary layer gaps and seal locations.

Validate the skeleton before adding sample-bag details, channels, covers, electronics detail, or cosmetic features.
