# design-for-3dp: reference

Where the numbers in SKILL.md come from. Measured 2026-12-14.

## 1. The slicer profile

Bambu Studio user presets, `%APPDATA%\BambuStudio\user\<id>\`:

- Machine: `Bambu Lab X2D 0.4 nozzle - No Retraction to AMS` (inherits Bambu Lab X2D 0.4 nozzle).
- Process: `0.2mm_slow` (inherits `0.20mm High Quality @BBL X2D` ← `fdm_process_dual_0.20_nozzle_0.4`
  ← `fdm_process_common`).
- Filaments: Polymaker / eSUN / Kexcelled ABS, FusRock ABS-GF25, Pixel HIPS; "No Heated
  Chamber" variants set chamber 0 °C and fan 60 %.

| Setting | Value | Where set |
|---|---|---|
| layer height / first layer | 0.2 / 0.2 mm | 0.20 HQ / common |
| line width (walls, infill, first layer) | 0.5 mm | 0.2mm_slow |
| top surface line width | 0.42 mm | common |
| wall loops | 4 | 0.2mm_slow |
| top / bottom shell layers | 5 / 5 (1.0 mm each) | parent / 0.2mm_slow |
| wall generator | Arachne | 0.2mm_slow |
| sparse infill | 40 % grid | 0.2mm_slow |
| elephant-foot compensation | 0.1 mm | 0.2mm_slow |
| XY hole / contour compensation | 0 / 0 | common |
| filament shrink | 100 % (no compensation) | filaments |
| bridge flow | 0.9 | 0.2mm_slow |
| seam | aligned, kept away from overhangs | common / 0.2mm_slow |
| support | normal(auto), threshold 45°, build plate only, top/bottom z gap 0, interface filament 2 (3 layers) | 0.2mm_slow |
| ABS nozzle / bed | 270 °C / 90–100 °C | filaments |
| ABS max volumetric speed | 15–16 mm³/s (ABS-GF 15) | filaments |

## 2. Derived sizes

Bead spacing for a 0.5 mm line at 0.2 mm layers (the slicer's rounded-rectangle bead model):
s = w − h·(1 − π/4) = 0.5 − 0.2·0.215 = **0.457 mm**.

Width of n beads side by side = w + (n − 1)·s:

| n | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| mm | 0.50 | 0.96 | 1.41 | 1.87 | 2.79 | 3.70 |

- One side's wall set (4 loops) = 1.87 mm. A wall up to 3.7 mm is all perimeters; above that
  infill appears in the middle.
- Top and bottom shells = 5 × 0.2 = 1.0 mm each, so a plate up to 2.0 mm thick is solid.
- Boss around a hole: 4 loops on each side → Ø ≥ hole + 2 × 1.87 ≈ hole + 4 mm.
- Chamfers against elephant foot: the slicer cuts each layer at its mid-height (0.1, 0.3, ...).
  A 45° bottom chamfer of height c insets the first layer by c − 0.1, so c = 0.3 insets it 0.2,
  and c = 0.4 insets layer one by 0.3 and layer two by 0.1.

To re-derive for another nozzle or profile: replace w, h, wall loops and shell layers, then
recompute this table, the floor minimum (shells × h) and the boss rule.

## 3. What the owner's parts show

Measured with the checker's forerunner on the part documents, read-only:

| Part | Z grid | Holes (vertical Ø) | Vertical edges | Bottom edge | Notable |
|---|---|---|---|---|---|
| rpi_turret_adapter / rpi_5_platform | all on 0.2 | 2.3, 2.8, 3.4, 6.2 | all rounded r0.8 | chamfer 0.3 all round | side holes 3.4/4.7/6.0 printed round |
| rpi_turret_adapter / platform_to_pitch_axis_adapter | all on 0.2 | 3.4, 4.7, 6.0 | rounds r1–30; inside corners sharp | chamfer 0.3 | stacked bridge layers at 3.6/3.8/4.0 |
| GM6020 RU85 Bearing Adapter | all on 0.2 | 2.8, 3.4, 5.4, 6.0, 9.7 + Ø13, Ø25 fits | some sharp | chamfer | bridge layers 8.4/8.6/8.8 |
| owmc_case_v2 / pcb_enclosure | all on 0.2 | 2.3, 3.4, 6.1 | r0.3 small, r2–5 big | modelled upside down (printed lid-down) | bridge layers 3.0/3.2/3.4 and 4.2/4.4/4.6 |
| owmc_case_v2 / display_frame | 2.1, 3.3, 4.1, 5.09 off grid | 1.8 | r0.3–3.25 | — | levels set by the bought-in display |
| RU85 Holder | all on 0.2 | 3.4, 4.7, 5.2, 5.4 | r0.5–4 + large arcs | chamfer | bearing seat Ø120.3 for a 120 bearing; seam-relief groove 2.0 × 2.0, r0.5, full height; bridge layers 4.6/4.8/5.0 |

Across every printed part: no overhang steeper than 45°; fillet radii 0.2–2 mm and chamfers
0.2–1 mm in the timelines (common: fillet 1, 0.8, 0.5; chamfer 0.2, 0.3).

The checker on rpi_turret_adapter: rpi_5_platform and platform_to_pitch_axis_adapter PASS.
dual_camera_adapter WARNs on a ~48 mm flat ceiling, 16–20 sharp outside edges and two filleted
bottom edges in either candidate orientation; its real print orientation was not known.

## 4. Worked example: 30 mm Z-clamp cube

A 30 mm cube printed on its bottom face. An M3×25 SHCS goes in from the bed side and runs up into
an insert at the top, so the preload squeezes the layers together in Z. Owner's conditions: the
head is flush with the bottom face or below it, and the tip stays inside the insert.

| Z (mm) | Feature |
|---|---|
| 0 – 0.4 | 0.4 chamfer on the counterbore mouth and the bottom perimeter |
| 0 – 4.4 | Ø6.0 counterbore; the head occupies 1.4–4.4, so its face is 1.4 below the bottom |
| 4.4 – 4.6 | bridge layer 1: solid except a 3.4 slot |
| 4.6 – 4.8 | bridge layer 2: solid except a 3.4 × 3.4 square |
| 4.8 – 25.6 | Ø3.4 clearance |
| 25.6 – 30 | Ø4.7 insert seat; the 3.85 mm insert sits flush at 26.15–30 |

- Tip = counterbore ceiling + screw length = 4.4 + 25 = 29.4. That leaves 3.25 mm in the insert.
  With the longest screw the length tolerance allows (+0.42, ISO 4759-1 grade A, js15), the tip
  reaches 29.82 and is still inside.
- For another screw length L: tip = `cb_h` + L. Keep `cb_h` ≥ 3.0 so the head stays below the
  face, and the tip at or under 30 − 0.42.
- Assembled in Fusion with the owner's screw and insert models, the interference check found only
  two contacts: the insert knurl in its seat, and the screw in the insert. The screw passes the
  bridge layers without touching them.
- The checker passes it (0 fail, 0 warn). The bridge square's four inside corners are reported as
  information.

## 5. Sources of the rules

- The owner's hole rules (6 / 4.7 / 3.4 / 2.8) come from the Voron community's design rules,
  as posted in the owner's message of 2026-12-14. "Anything else is a bearing hole or
  over-extruded."
- The owner set: orientation first, 0.2 grid, 0.4 nozzle, Voron 5/5/4, plastic behaviour, fillet
  vertical edges, chamfer bottom perimeters, bridges preferred over supports (support permitted).
- The seam relief was explained by the owner on 2026-12-14 (RU85 holder).
- Everything else (bridge lengths, fit clearances, warping thresholds, layer strength) is
  general FDM engineering practice, marked in SKILL.md as starting values where not measured.
