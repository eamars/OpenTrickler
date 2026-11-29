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

1. **Read the step's part of the tree** with a read-only script (`readOnly: true`). `fmv.tree(under, depth)` prints every body path that contains `under`, down to `depth` levels, with `[hidden]` where the design hides it and its box in mm (min x, y, z, max x, y, z):

   ```python
   import sys, importlib
   sys.path.insert(0, r'C:/workspace/OpenTrickler/tools')
   import fusion_manual_view as fmv; importlib.reload(fmv)

   def run(_context: str):
       fmv.tree('scale_shield_lower_assembly', 3)
   ```

   Always give `under`: the whole design is about 600 occurrences and overflows the tool result. Start with `fmv.tree('', 1)` for the top level. Hardware is named by size (`M3x12 SHCS v1:3`, `M3 Threaded Insert v1:7`).
2. **Find the install direction** from the boxes: a screw goes in from the side its head is on (in v3 the lower-assembly screws go in from below).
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

   It must print `restored: ... visibility mismatches 0`. It also prints the camera it fitted and, in pixels of the picture, the box of the whole drawing and of each highlighted group; place the labels from those numbers. Look at the raw PNG with the Read tool and change the view `direction` if parts hide each other.
5. **Annotate**:

   ```bash
   venv/Scripts/python.exe tools/manual_annotate.py "STL/A&D FX Shield/manual_views.json" fx_shield_lower_assembly <scratchpad>/raw.png <scratchpad>/out.png
   ```

   It exits non-zero with `LABELS MISPLACED` when a label sits within 40 px of the drawing or runs off the picture, and names the label. Move it and run again; re-annotating does not need Fusion.
6. **Show the owner** the result (SendUserFile) before it replaces anything under `resources/`. Only when they accept, write it to `STL/<assembly>/resources/<name>.png`, the file name the README already links. Commit only when asked.
7. **For a new step, write its README text with the picture**, in the form the READMEs already use: one sentence that gives the count and size of the hardware and links each printed part's STL (`Use 4x M3x12 SHCS to join [a.stl](a.stl) and [b.stl](b.stl).`), then the picture. Heatset inserts get their own step under "Component Prep" before the screws that use them. Count the hardware from the tree, and add it to the README's BOM and the part to its print table. **Mark everything optional as optional, everywhere it appears**: the step text starts with `**Optional: <feature>.**`, and the BOM and print table rows say so in Remarks. The Neopixel LEDs and the servo gate are optional (the owner, November 2026).

## How the render works, and why

Each point cost a failed render before it was found.

- **Design workspace for the capture.** In the Animation workspace the viewport draws from the storyboard and ignores visibility set through the API. The script switches to `FusionSolidEnvironment`, renders, and switches back.
- **Fetch the viewport after switching workspace.** A viewport taken before the switch renders a blank white image.
- **The unit is the body, not the occurrence.** Several printed parts are bodies of one component (the controller enclosure's top and bottom; the display case's bottom and two alternative tops), and loose bodies can sit in the root component (until v45 the display adapter and the shutter blank did; they are components now). A view that could only name occurrences could not pull the enclosure halves apart, and drew the root bodies into every picture.
- **Explode with temporary copies, not by moving parts.** Joints snap a moved occurrence straight back (`transform2` is accepted and silently undone). The script hides the real part and draws a copy of its bodies at the offset as custom graphics (`TemporaryBRepManager.copy` + `CustomGraphicsGroup.addBRepBody`). Custom graphics are not saved with the design.
- **Everything that stays in place is the real model.** A body the view leaves out has its own light bulb switched off (this works in linked components too) and is switched back on afterwards. Copies are only for parts pulled apart. A body's light bulb belongs to its component, so when two occurrences of one component must keep different bodies, those occurrences are drawn as copies instead.
- **What the design hides stays hidden.** Alternative parts (the unused rotary tubes) are switched off in the design; a `show` pattern does not switch them on. A pattern that matches only hidden bodies is an error.
- **The blue is Fusion's selection highlight**, the owner's own method: the script adds the highlighted parts (or their copies) to `ui.activeSelections` and `saveAsImageFile` draws them blue. A colour set on the custom graphics was tried first: in wireframe style it only tints the edges, with no fill.
- **A hidden parent hides everything below it**, so the script keeps every ancestor of a part Fusion draws lit.
- **Joint glyphs are hidden** through `isJointsFolderLightBulbOn` on every component; otherwise they print as small icons all over the line art.
- **Restore in `finally`**: selection, custom graphics, visibility (parents first, then root bodies), joint folders, workspace, visual style and camera. A failed render leaves nothing behind.
- **Camera**: orthographic, a view `direction` (from target to eye) in design axes, `up` +Z. The script fits the rest itself: it projects the box of every drawn body, exploded ones at their offset, centres on them and sizes the picture so the drawing fills at most 70% of it, which leaves paper for labels. Fusion's own fit-to-view ignores the exploded copies. `viewExtents` is the height of the picture in cm (measured: a 179.4 mm ring is 863 px of 1440 at 30 and 431 px at 60, the same in a 1000x1000 and a 2000x800 picture), so a pixel position follows from a position in mm. Measured with Fusion's window wider than tall; not checked for a tall window or a picture taller than wide.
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
   "camera": {"direction": [0.9, -1.3, -0.75]},
   "labels": [{"type": "pill", "text": "M3x12 SHCS", "at": [440, 1170]},
              {"type": "note", "title": "SCREW FROM BELOW",
               "lines": ["Screws pass through the base ring and", "pan cover into the shield's inserts."],
               "at": [1330, 1180]}]}]}
```

- `name` is the PNG name under `resources/` without `.png`.
- `show`, `hide`, `explode.match`, `highlight` are substrings of a body path: the occurrence `fullPathName`, `+`, the body name (`A&D FX Shield with LED v11:1+scale_shield_lower_assembly:1+M3x12 SHCS v1:1+Body1`, `OpenTrickler_pico_expansion_board_fx_shield_mount_case v39:1+pico_expansion_board_enclosure_side_mnt_top`); a body of the root component is its name alone. A pattern that ends in a number does not match a longer number: `Insert v1:1` is not `Insert v1:10`. Leave Fusion's `v11` version suffixes out where you can; they change when the owner saves a linked design. The script fails when a pattern matches nothing in the view.
- Fusion allows two occurrences with one name under one parent (`scale_shield_upper_assembly` holds two `M3x8 SHCS v1:1`: a corner screw and a display adapter screw). The second one's path ends in `#2`, so `M3x8 SHCS v1:1#2` names it alone; `tree()` prints it that way.
- A pattern that starts with `^` matches only at the start of the path: `^M3x8 SHCS v1:2` is the screw at the root, not the one of the same name inside an assembly.
- A sub-assembly that sits tilted (the display case) is pulled apart along its own axis: read `transform2` of its occurrence, take the column of the axis, and scale it into `offset_mm` (the display case's thickness axis is `[0, 0.9, 0.436]`).
- Pictures that show the whole machine with the controller PCB or a display module copy several hundred bodies and take about a minute each. The MCP call may time out while Fusion finishes: render one view per call, then check that the PNG is there and that the design has no custom graphics group left.
- `"style": "shaded"` on a view renders it shaded in the model's own colours instead of line art, and the annotate step leaves its colours alone. It is for the overview picture that opens a section (the owner keeps those shaded); steps stay line art. A shaded picture must be the viewport's own drawing of the real model: a copy has no edges and a flat look, and the owner rejected such pictures as "rendered" (November 2026). So a shaded view cannot pull parts apart; the script fails if it would need a copy.
- Make a pattern as narrow as the step: `M3x12 SHCS` alone also moved the servo hanger screws of the front body, which share the name. Start it with the assembly (`scale_shield_lower_assembly:1+M3x12 SHCS`).
- A view draws the bodies that match `show` and not `hide`. Nothing else appears.
- `offset_mm` moves the part along its install axis, away from where it goes, in the axes of the open design. Stack the offsets in assembly order so each part is clear of the next (the screws end up furthest out). A body takes the first `explode` entry it matches. A sub-assembly that sits tilted in the open design (the display case does) has no design axis along its install direction; work the offset out from its `transform2`.
- `camera.direction` is all a view needs. `target_mm`, `extents` and `up` are there to pin a view the fit gets wrong.
- Label `at` is in pixels of the rendered image: a pill's centre, a note's top-left.
- A `path` label draws a cable over the drawing: `{"type": "path", "colour": "red", "points_mm": [[x, y, z], ...]}`, through points in mm in design axes, as a smooth curve. `"dashed": true` is for the stretch hidden inside a part. Colours are `red`, `blue`, `grey`; a note takes the same `"colour"` for its heading, so a note can name the cable of its colour. The points are placed with the camera the render writes beside the raw picture (`raw.png.json`), so a path stays on its feature when the view changes. Paths are not checked for clearance. The owner does not model cables: read the openings and channels from the model, draw the route, and have the owner confirm it.

## The visual style

Read from the Voron 2.4r2 manual (`Assembly_Manual_2.4r2.pdf`, pages 31, 37, 39, 46; colours and fonts taken from the PDF itself, not by eye).

**Drawing**
- Line art only: Fusion's "wireframe with visible edges only", thin black edges, no shading, no hidden lines.
- Page off-white `#F7F8FA`, not white (the annotate step multiplies the white paper to it; black lines stay black). Fusion leaves a faint grey mirror image of the model under it in the raw render; the annotate step turns anything that faint into paper.
- **Everything installed so far is in the picture.** Within a sequence of steps, each picture shows the parts the earlier steps put on, plus this step's parts pulled apart. The owner's rule for the whole document base (November 2026): after the OpenTrickler body is on the adapter plate, the sliding door picture shows the body too. Leave an installed part out only when it would hide what the step is about, and then say so on the picture with a grey note (`"colour": "grey"`, heading like `REAR BODY HIDDEN`) and in the step text. The owner: "add a note if any part is intentionally hidden for purpose."
- Parts pulled apart along the install axis, in the order they go together; each hardware item sits just out of its hole, in line with it.
- When a picture replaces one already in `resources/`, read the old one first and take a similar view, so the manual keeps its look. Close is enough (the owner: "You don't need 100% accurate"); a different view is right when the old one would hide the hardware of the step.
- Isometric-like view, orthographic, looking at the side the hardware goes in from (from below for screws that go in from below).

**Hardware highlight**
- Every piece of hardware in the step is blue: Fusion's selection highlight, softened in the annotate step to a pale `#A0BEE6` with the dark outline kept, matching Voron's pale hardware. Printed parts stay line art.

**Hardware pill** (one per hardware type in the picture, not per piece)
- Fully rounded pill, fill `#77A5D7`, white text, Nunito Regular (`tools/fonts/Nunito[wght].ttf`, SIL OFL; licence beside it).
- Text is the hardware name as in the BOM: `M3x12 SHCS`, `M3x6 BHCS`, `Heatset Insert` (the design calls it `M3 Threaded Insert`). Size only, no count; the README text gives the count.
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
