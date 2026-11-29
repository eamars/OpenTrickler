---
name: fusion-manual-render
description: Use when an assembly-manual picture under STL/<assembly>/resources/ must be made or redone from the live Fusion 360 design - rendering an exploded line-art view through the Autodesk Fusion MCP, highlighting the hardware in blue, and annotating it in the Voron manual style (hardware pills, red/grey notes).
---

# Assembly-manual pictures from Fusion, Voron style

The assembly READMEs (`STL/<assembly>/README.md`) show one picture per step: line art of only the parts in that step, pulled apart along their install axis, with the hardware in blue and a label naming it. The owner modelled the style on the Voron 2.4 assembly manual. This skill makes those pictures from the open Fusion design, so they can be redone whenever the model changes.

Two stages, two scripts, one spec per assembly:

| Stage | Runs in | Script |
|---|---|---|
| Render the view | Fusion's Python, through the MCP | `tools/fusion_manual_view.py` |
| Annotate | the repo venv | `tools/manual_annotate.py` |
| Spec of every view | | `STL/<assembly>/manual_views.json` |

The render never changes the design and the annotate step never needs Fusion, so labels can be tuned without re-rendering.

## Before you start

- **Fusion must be running with the design open**, and the Fusion MCP connected. The tools are deferred: load `mcp__Autodesk_Fusion__fusion_mcp_read` and `mcp__Autodesk_Fusion__fusion_mcp_execute` with ToolSearch.
- Check the active document: `fusion_mcp_read` with `queryType: "document", operation: "open"`. For the shield it is `A&D FX Shield v3` in the OpenTrickler folder.
- `app.activeProduct` is not the Design when the owner left Fusion in the Animation workspace (they usually do). Always take the design with `doc.products.itemByProductType('DesignProductType')`.
- Close any open command dialog in Fusion first; a writing script cannot run while one is open.
- **Never save the document.** The render toggles visibility and puts it back, so Fusion shows the document as modified; the owner closes without saving or carries on.

## The path

1. **Read the component tree** with a read-only script (`readOnly: true`): walk `root.occurrences` and print `fullPathName`, `isLightBulbOn`, body count. Hardware is named by size (`M3x12 SHCS v1:3`, `M3 Threaded Insert v1:7`); that name is also the label text, minus the ` v1:n`.
2. **Find each part's place**: print `o.boundingBox` (cm) and `o.transform2` for the parts of the step. The install direction follows from where the screw head sits relative to the part (in v3 the lower-assembly screws go in from below).
3. **Write the view** in `manual_views.json` (format below).
4. **Render** by sending this wrapper with `fusion_mcp_execute`, `featureType: "script"`:

   ```python
   import sys, importlib
   sys.path.insert(0, r'C:/workspace/OpenTrickler/tools')
   import fusion_manual_view as fmv; importlib.reload(fmv)

   def run(_context: str):
       fmv.render(r'C:/workspace/OpenTrickler/STL/A&D FX Shield/manual_views.json',
                  'fx_shield_lower_assembly', r'<scratchpad>/raw.png')
   ```

   It must print `restored: ... visibility mismatches 0`. Look at the raw PNG with the Read tool and adjust the camera before labelling.
5. **Annotate**:

   ```bash
   venv/Scripts/python.exe tools/manual_annotate.py "STL/A&D FX Shield/manual_views.json" fx_shield_lower_assembly <scratchpad>/raw.png <scratchpad>/out.png
   ```

   It exits non-zero with `LABELS TOO CLOSE` when a label sits within 40 px of the drawing, and names the label. Move it (or widen the camera) and run again; re-annotating does not need Fusion.
6. **Show the owner** the result (SendUserFile) before it replaces anything under `resources/`. Only when they accept, write it to `STL/<assembly>/resources/<name>.png`, the file name the README already links. Commit only when asked.

## How the render works, and why

Each point cost a failed render before it was found.

- **Design workspace for the capture.** In the Animation workspace the viewport draws from the storyboard and ignores visibility set through the API. The script switches to `FusionSolidEnvironment`, renders, and switches back.
- **Fetch the viewport after switching workspace.** A viewport taken before the switch renders a blank white image.
- **Explode with temporary copies, not by moving parts.** Joints snap a moved occurrence straight back (`transform2` is accepted and silently undone). The script hides the real part and draws a copy of its bodies at the offset as custom graphics (`TemporaryBRepManager.copy` + `CustomGraphicsGroup.addBRepBody`). Custom graphics are not saved with the design.
- **The blue is Fusion's selection highlight**, the owner's own method: the script adds the highlighted parts (or their copies) to `ui.activeSelections` and `saveAsImageFile` draws them blue. A colour set on the custom graphics was tried first: in wireframe style it only tints the edges, with no fill.
- **A hidden parent hides everything below it**, so the script keeps every ancestor of a shown part lit.
- **Joint glyphs are hidden** through `isJointsFolderLightBulbOn` on every component; otherwise they print as small icons all over the line art.
- **Restore in `finally`**: selection, custom graphics, visibility (parents first), joint folders, workspace, visual style and camera. A failed render leaves nothing behind.
- **Camera**: orthographic, `target_mm` and a view `direction` (from target to eye) in design axes, `up` +Z. `viewExtents` does not scale the picture linearly or predictably; try a value, look, adjust (24 crops the lower assembly tight, 30 leaves room for labels at 1920x1440). Fit-to-view ignores the exploded copies, so it is not used.
- **Units**: the spec is in mm; the Fusion API works in cm (the script converts).

## manual_views.json

```json
{"size": [1920, 1440],
 "views": [{
   "name": "fx_shield_lower_assembly",
   "show": ["scale_shield_lower_assembly:1"],
   "hide": [],
   "explode": [{"match": "scale_pan_cover:1", "offset_mm": [0, 0, -30]},
               {"match": "M3x12 SHCS", "offset_mm": [0, 0, -110]}],
   "highlight": ["M3x12 SHCS"],
   "camera": {"target_mm": [80, 36, -95], "direction": [0.9, -1.3, -0.75], "extents": 30},
   "labels": [{"type": "pill", "text": "M3x12 SHCS", "at": [400, 1170]},
              {"type": "note", "title": "SCREW FROM BELOW",
               "lines": ["Screws pass through the base ring and", "pan cover into the shield's inserts."],
               "at": [1330, 1180]}]}]}
```

- `name` is the PNG name under `resources/` without `.png`.
- `show`, `hide`, `explode.match`, `highlight` are substrings of the occurrence `fullPathName` (`A&D FX Shield with LED v11:1+scale_shield_lower_assembly:1+M3x12 SHCS v1:1`). Leave Fusion's `v11` version suffixes out where you can; they change when the owner saves a linked design. The script fails when a pattern matches nothing.
- `offset_mm` moves the part along its install axis, away from where it goes. Stack the offsets in assembly order so each part is clear of the next (the screws end up furthest out).
- Label `at` is in pixels of the rendered image: a pill's centre, a note's top-left.

## The visual style

Read from the Voron 2.4r2 manual (`Assembly_Manual_2.4r2.pdf`, pages 31, 37, 39, 46; colours and fonts taken from the PDF itself, not by eye).

**Drawing**
- Line art only: Fusion's "wireframe with visible edges only", thin black edges, no shading, no hidden lines.
- Page off-white `#F7F8FA`, not white (the annotate step multiplies the white paper to it; black lines stay black).
- Only the parts of this step. Earlier steps' parts only when the new part goes onto them.
- Parts pulled apart along the install axis, in the order they go together; each hardware item sits just out of its hole, in line with it.
- Isometric-like view, orthographic, looking at the side the hardware goes in from (from below for screws that go in from below).

**Hardware highlight**
- Every piece of hardware in the step is blue: Fusion's selection highlight, softened in the annotate step to a pale `#A0BEE6` with the dark outline kept, matching Voron's pale hardware. Printed parts stay line art.

**Hardware pill** (one per hardware type in the picture, not per piece)
- Fully rounded pill, fill `#77A5D7`, white text, Nunito Regular (`tools/fonts/Nunito[wght].ttf`, SIL OFL; licence beside it).
- Text is the hardware name as in the BOM: `M3x12 SHCS`, `M3x6 BHCS`, `Heatset Insert`. Size only, no count; the README text gives the count.
- Placed next to the group it names, in clear paper; no leader line. At least 40 px from any drawn line (the script checks); the owner's feedback on the first try was that text must sit away from the part.

**Note** (only when the picture alone could mislead)
- Red uppercase heading `#EF4135`, then one or two short grey lines `#9C959E`, same font and size, left aligned.
- Says what to check or what is easy to get wrong (direction, orientation, "do not over-tighten"), not what the picture already shows.
- Put it in the empty corner the drawing leaves, also at least 40 px clear.

**Attention circle** (Voron uses it; not scripted yet)
- Open circle, 3 pt stroke in `#77A5D7`, around the one detail a note refers to.

**Sizes at 1920x1440**: pill text 34 px, note text 30 px, line spacing 1.5. Keep that size so every picture in a README reads the same.

## Traps

- The MCP screenshot (`fusion_mcp_read` `screenshot`) shows the viewport as it is; `saveAsImageFile` re-renders at full size and includes the selection highlight. Use the latter for the manual.
- A selection made in Fusion by hand is cleared by the script.
- Pillow is in the repo venv; run the annotate step with `venv/Scripts/python.exe`.
- `tools/*.py` is tracked through an exception in `.gitignore` (the repo ignores `*.py*`); scripts elsewhere are not.
- Write raw renders and trials to the scratchpad, not into `resources/`.
