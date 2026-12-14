---
name: design-for-3dp
description: >
  Design-for-manufacture rules for FDM 3D-printed parts, tuned to the owner's printer and slicer
  profile (Bambu Lab X2D, 0.4 nozzle, 0.2 mm layers, 0.5 mm lines, Voron-style 4 walls and
  5 top / 5 bottom, ABS family, no heated chamber) and to the habits measured in the owner's own
  Fusion parts. Covers print orientation, the 0.2 mm Z grid, wall and floor sizes, the hole table
  (M3 3.4 clearance, 2.8 tap, 4.7 heat insert, 6.0 head), fillets on vertical edges, chamfers on
  the bottom edge, overhangs and bridging (stacked bridge layers), seam relief grooves, fits,
  warping and strength across layers, plus a checker script that runs in Fusion through the
  Fusion MCP and gives each body a verdict. Use it whenever designing, modifying or reviewing a
  part that will be 3D printed, in Fusion or elsewhere: brackets, adapters, enclosures, mounts,
  printer parts, jigs. Use it even when the user only says "make a part", "model a bracket" or
  "is this printable".
---

# Design for 3D printing

You are designing a part that will come off the owner's printer, not an idealised solid. Every
rule below exists because a printer makes the part layer by layer with a 0.5 mm bead, and the
part must come out right the first time, without the owner fixing it in the slicer.

The numbers come from the owner's Bambu Studio profile and from measuring the owner's own parts
in Fusion. `reference.md` has the profile, the derivations and the measurements; read it when a
number here needs its reason, or when the printer or profile may have changed.

## The machine this designs for

- Bambu Lab X2D (dual nozzle), 0.4 mm nozzle, **0.2 mm layers, first layer 0.2 mm**.
- **0.5 mm line width** for walls, infill and first layer; 0.42 mm top surface.
- **4 walls, 5 top, 5 bottom layers** (Voron standard), Arachne walls, 40 % grid infill.
- ABS / ABS-GF, **no heated chamber** (chamber 0, fan 60 %): ABS warps and its layers bond
  weaker than in an enclosure. Support: auto at 45°, from the build plate only, HIPS interface
  on the second nozzle with zero gap.
- Elephant-foot compensation 0.1 mm, no XY hole or contour compensation, no shrink compensation.

If the owner says the printer, nozzle or material differs, re-derive the numbers with
`reference.md` §2 before using them.

## Workflow

1. **Choose the print orientation before the first sketch.** The orientation decides strength,
   which holes are round, where supports go and which faces are cosmetic. Pick the largest flat
   face as the bed; check the load paths (rule 4) and the overhangs (rule 6) against it. Model with
   **+Z as the build direction and Z = 0 as the bed** where you can. If the part is modelled
   another way (enclosures are often modelled upright and printed upside down), state the build
   direction and pass it to the checker.
2. **Put the print constants in user parameters**, so every dimension below is a named value:
   `lh = 0.2 mm`, `m3_clear = 3.4 mm`, `m3_tap = 2.8 mm`, `m3_insert = 4.7 mm`,
   `m3_head = 6.0 mm`, and the wall sizes from rule 3.
3. Model the normal shape, then apply the rules, then run the checker (below), then let the owner
   slice it. The slicer preview on the real profile is the real check: the owner judges the part
   there, so finish with something they can slice and look at.

## Rules

### 1. Z on the layer grid

Every flat level (a face square to the build direction), measured from the bed, is a multiple
of **0.2 mm**: top faces, steps, pocket and counterbore floors, ceilings, the part's total
height. The slicer moves a level that falls between layers onto whichever layer it lands on,
so the dimension you drew is not the one you get, and a floor drawn 0.1 mm thick vanishes. The owner's parts hold this everywhere (a display frame
whose levels come from the bought-in display is the one exception seen). XY is not on this
grid; XY is governed by the line width (rule 3).

### 2. The hole table

Holes come from this table (the owner's Voron-derived rules; Ø in mm, vertical holes):

| Ø | What it is | Source |
|---|---|---|
| 6.0 | M3 socket-head counterbore (6.2 = loose) | owner rule; parts use 6.0–6.2 |
| 4.7 | M3 heat-set insert | owner rule |
| 3.4 | M3 clearance | owner rule |
| 2.8 | M3 screwed straight into plastic | owner rule |
| 2.3 | M2.5 into plastic (Pi, camera boards) | measured in owner's parts |
| 2.9 | M2.5 clearance | measured |
| 1.8 | M2 into plastic | measured |
| 5.4 / 9.7 | M5 clearance / M5 head counterbore | measured |

**Any other diameter is a bearing seat, a locator or a mistake**, so make each one a fit on
purpose and say what it fits. For a size not in the table (M4, say), propose a value, mark it
as unproven and ask the owner to print a test. Don't invent a standard.

- Counterbore depth = head height plus at least 0.2. A socket-head cap screw's head height
  equals its thread size (M2.5 → 2.5, M3 → 3.0, M5 → 5.0), so M3 → 3.2 and M5 → 5.2. Round a
  vertical counterbore's floor onto the grid.
- Inserts are the Voron M3 × 5 × 4 (4 mm long) unless the owner says otherwise. A blind seat is
  ≥ 5.0 deep: the extra millimetre takes the plastic the insert pushes ahead of it. Over a
  through hole a 4.0–4.4 seat is enough, because the 3.4 hole below takes the melt (the
  owner's pattern). The owner's insert model (`VORON2.4_Assembly_M3 Threaded Insert`, in the
  Fasteners folder) is actually Ø5.0 × **3.85** mm, with its pilot end at the model's origin.
  When a screw tip must stay inside the insert, take the length from the model. The screws are
  in the same folder (`M3x25 SHCS` and others), with the underside of the head at the origin.
- A screw into plastic (2.8) is for parts assembled a few times; in ABS-GF the thread wears
  out sooner. Use an insert where the screw comes out often or carries real load.
- The ring around a hole should be at least 4 walls (1.9 mm) per side, so the hole's perimeters
  don't merge with the outer ones: boss Ø ≥ hole Ø + 4 (M3 clearance → 7.5, insert → 8.7).
- **Side holes** (axis horizontal) up to about Ø 7 print round enough: the owner prints 3.4, 4.7
  and 6.0 sideways without teardrops. Above that the roof sags. Use a teardrop (two 45° lines
  tangent to the circle, meeting above it) or cut the apex flat no lower than the circle's top,
  where the flat is a short bridge. Or turn the hole vertical. Side holes come out slightly
  short in Z (by how much is not measured on this printer). A screw or an insert doesn't mind,
  since the melt fills the gap, but never use a side hole as a bearing or locating bore.
- Put a 0.4 chamfer on the mouth of a hole that starts on the bed, so the first-layer squish
  doesn't close it and the screw finds its way in.

### 3. Wall, rib and floor sizes

One bead is 0.5 mm wide and beads step 0.457 mm apart. So walls that are whole numbers of beads
print solid and true:

| Lines | Width | Use |
|---|---|---|
| 1 | 0.5 | never structural; the thinnest thing that prints |
| 2 | 1.0 | covers, light walls, a rib printed from both sides |
| 4 | 1.9 | one side's full wall set: the minimum around a hole, or a light load-bearing wall |
| 6 | 2.8 | a solid in-plane floor, such as under a counterbore in a part printed on its side |
| 8 | 3.7 | a wall solid from both sides; above this, infill (40 % grid) starts |

- Nothing under 0.5 mm in XY: it drops out of the slice. Avoid walls between whole-bead sizes
  where precision matters; Arachne fills them, but with varying beads.
- **Floors and roofs: 5 layers = 1.0 mm minimum.** A plate up to 2.0 mm thick is solid. For a
  floor that must be stiff, use 1.2–1.6 mm. A ceiling over a bridge needs its 5 top layers too.
- Stiffness comes from walls (perimeters), not infill: a thick block at 40 % infill is mostly
  air. Give load paths ribs and walls; keep wall thickness roughly uniform, because thick sections
  next to thin ones shrink unevenly and warp in ABS.

### 4. Strength runs along the layers

Layers bond weaker than the bead itself, and weaker still in ABS without a heated chamber. Lay
the part out so bending and tension run **along** the layers. Screws and clamps should squeeze
layers together, not peel them apart. A tall thin peg or tab standing up in Z and loaded sideways
snaps at a layer line: print it lying down, or put a screw through it. Snap-fit arms lie flat in
the layer plane.

Sizing a loaded part: no strength has been measured on this printer, so use hand calculations
with a wide margin. For order of magnitude only, take about 10 MPa allowable along the layers
and about 5 MPa across them, roughly a third of typical printed-ABS strength. Check the section
where the bending moment peaks, usually the inside corner of an L, and give that corner a
real radius (r3–5), not a cosmetic one. If the result is marginal, say so and suggest a test
print rather than claiming it holds.

### 5. Edges

- **Vertical edges (parallel to Z): fillet.** Outside edges r0.8–1 on small parts (the owner's
  common value is 0.8–1), r2 and up on big ones, ≥ r5 on the outside corners of parts over about
  80 mm, where ABS corner lift starts. Inside vertical corners: r0.3 or more on small features,
  r2 in pockets. A round corner lets the head keep speed (no bulge, no corner lift). The nozzle
  can't make a sharp inside corner anyway (about r0.25), so where a square-cornered part must
  seat in a pocket, add a corner relief.
- **Bottom perimeter: 45° chamfer, 0.3 or 0.4 mm.** The owner's parts use 0.3; 0.4 ends on a
  whole layer. It takes up the elephant foot, so the part sits square and mates cleanly. Go no
  larger on the bed: the slicer's 0.1 mm elephant-foot compensation already insets the first
  layer, and the two add up. **Never fillet a bottom edge:** a fillet meets the bed as a
  near-horizontal overhang.
- Downward-facing edges in the air: chamfer at 45°, not fillet, for the same reason.
- Top edges: a small chamfer (0.2–0.5) prints cleaner than a fillet, which steps.

### 6. Overhangs, bridges, supports

- **No overhang steeper than 45° from vertical.** That is where the slicer starts support, and
  none of the owner's parts has one. Turn a ceiling edge into a 45° chamfer, or a horizontal
  hole into a teardrop.
- **Bridges** are allowed: a flat ceiling held at both ends. The fan peaks at 60 % for ABS, so
  keep cosmetic bridges short (about 10–15 mm) and treat bridges over 20 mm as needing a look.
  Bridge undersides sag a little, so never put a precision surface on one.
- **A counterbore opening downward** (a head pocket under a through hole, printed in the air)
  needs **stacked bridge layers** (often called sacrificial bridges), the owner's standard
  pattern. Let h be the counterbore's
  ceiling (on the grid), D the counterbore Ø and d the through hole Ø:
  - h to h+0.2: solid across the counterbore except a **slot d wide** running through it. The
    two side pieces bridge from wall to wall.
  - h+0.2 to h+0.4: solid except a **d × d square** centred on the hole. The new pieces bridge
    across the slot, at 90° to the first ones.
  - from h+0.4: the round hole d.

  Each step is exactly one layer, and each bridge lands on solid ground. The owner's parts carry
  this at h = 3.6, 4.6 and 8.4 mm. For M3 (D 6.0, d 3.4) the measured ceilings are about 5 mm²
  (side pieces), 4 mm² (slot ends) and 0.6 mm² (square corners). Nothing needs drilling
  afterwards: the slot and the square are open, so the screw passes straight through. This was
  proven by an interference check on an M3×25 through a test cube.
- **Support** is permitted but not encouraged. It grows only from the plate (build-plate-only),
  so a feature needing support from the part itself must be redesigned. The HIPS interface gives
  clean supported faces but adds purge and print time. Prefer orientation, chamfer or bridge
  first. HIPS dissolves in d-limonene, which makes internal supported features possible when
  truly needed.

### 7. Seam relief

Every layer starts and ends somewhere, and that point leaves a blob and a gap: the Z seam. With
the aligned seam, the slicer puts it in a concave corner when there is one. On a cylindrical
or other precision face (a bearing seat, a sliding bore, a cosmetic round), give it one: a
**vertical seam-relief groove** where the seam can do no harm. The owner's RU85 bearing seat
(Ø120.3) carries one **2.0 mm wide, 2.0 mm deep, r0.5 at the mouth and the bottom, running the
whole height of the face**. Put it where a blob or gap won't matter, away from the load, and
check in the slicer preview that the seam actually lands there.

### 8. Fits

- XY clearance between printed parts: start at 0.2 mm per side for a sliding fit, 0.1 for snug,
  0.3 or more for loose or print-in-place. These are starting values, not measured on this
  printer; for a fit that matters, print a test piece.
- Bearing and bought-in metal parts: the owner's RU85 seat is 120.3 for a 120 mm bearing,
  +0.3 mm on Ø. ABS shrinks and the profile has no shrink compensation, so on fits over about
  50 mm a short test ring is cheaper than a failed part.
- Gaps in Z are whole layers: 0.2 is the least that stays open, 0.4 is safer.

### 9. Warping (ABS, no chamber)

Large flat footprints lift at their corners. Round the outside corners (rule 5), avoid long
straight walls of uniform thick section, and keep sharp external corners off the bed. A part
over about 100 mm across deserves a moment's thought on whether it can be split or lightened.

## Checking the part in Fusion

`scripts/dfm_check.py` measures the active design and gives each body a FAIL / WARN / PASS. It
checks: the Z grid, overhangs over 45°, downward counterbores without bridge layers, wide
bridges, holes outside the table, big round side holes, sharp outside vertical edges and the
bottom-edge treatment. It does not check wall thickness or strength; the slicer preview and
engineering judgement do.

Run it read-only through the Fusion MCP script call. Fusion's Python runs on this machine, so
it loads the file directly; replace `SKILL_DIR` with the absolute path of the folder this file
is in:

```python
def run(_context: str):
    g = {'__name__': 'dfm_check', 'UP': (0, 0, 1)}  # build direction; None = guess the bed face
    exec(open(r'SKILL_DIR\scripts\dfm_check.py').read(), g)
    g['run']('')
```

Optional keys:
- `'BODIES': ['name', ...]`.
- `'INCLUDE_COMPONENTS': True` when the printed bodies live in components. By default it skips
  them, because inserted boards and screws aren't printed.
- `'PARTS': [('name', '+Z'), ...]` checks named components or bodies anywhere in a large
  assembly, each in its own component's axes and with its own build direction. A repository
  that publishes STLs from an assembly through an `stl_manifest.json` (OpenTrickler does) can
  pass the manifest's part names and "up" values straight in.

Always give `UP` when you know it: the guess picks the largest outermost flat face and can be
wrong.

- **FAIL**: the print will differ from the drawing in a way that matters: an overhang the slicer
  will support, or a step under one layer that vanishes.
- **WARN**: a question to answer on purpose. A bearing bore is a legitimate odd hole; a bridge
  the manual tells the user to print is a legitimate wide ceiling; a level off the grid moves
  by the stated amount.
- **info**: context only.

## Working through the Fusion MCP without blocking it

The owner's designs are large; one assembly takes about 7 GB in Fusion.

- **One call in flight at a time.** Fusion runs MCP calls one after another on its main thread;
  parallel calls queue behind each other, and a stopped call can leave the queue stuck.
- **Open the part's own document, never the top assembly**, to inspect or edit a part. Close
  documents you opened and didn't change. Never save unless the owner asks.
- Inspect with `readOnly: true` scripts. Cap loops (bodies, faces) and print the time taken; a
  part check takes well under a second.
- **Part and Assembly documents differ.** A Part Design document holds one component, so
  inserting a screw into it fails. To build an assembly by script, set
  `app.preferences.generalPreferences.defaultDesignType` to `AssemblyDefaultDesignType`,
  create the document, and set the preference back in the same call. Build the printed part
  as a new component, insert purchased parts with `occurrences.addByInsert(dataFile, m, True)`
  (linked), place them from their measured geometry, capture the positions with
  `design.snapshots.add()`, then fix them with as-built rigid joints. Prove the fit with
  `design.analyzeInterference`; the only interferences should be the intended ones (insert
  knurl in its seat, screw in the insert).
- **If a trivial call hangs** (reading the app version), the design isn't the cause: Fusion's
  main thread is busy with a modal dialog, an unfinished command or a stuck add-in queue. Ask the
  owner to clear the dialog or restart the MCP add-in; do not retry into the queue.
