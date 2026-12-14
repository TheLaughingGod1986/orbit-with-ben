#!/usr/bin/env python3
"""J5893: build PROMPTS_v03.json (literal row prompts + resolved full Flow text for a future guide-assisted driver)."""
import hashlib, json, sys
from pathlib import Path

def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()

OUT = Path(sys.argv[1])
v02 = json.load(open(sys.argv[2]))
v02p = {r["row_id"]: r for r in v02["rows"]}

# Base route text (HOS 006 _flow_still_v01.py STYLE_LOCK + still_prompt; 013 _mint_flow_v01_pass1.py look + core tail), unchanged there.
BASE_STYLE_LOCK = ("STYLE LOCK from the attached stills: the same premium Animistry-class 3D cartoon "
                   "look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light. "
                   "Use them for look only; do not copy their objects or layout.")
LANDSCAPE = "LANDSCAPE 16:9 wide single still frame, the opening frame of a shot."
LOOK = "History of Science locked look: premium Animistry-class 3D cartoon, finished materials, warm cinematic period light."
CORE_TAIL = " Opening frame only. No readable words, numbers, letters or text anywhere."
HARD_REJECT = ("HARD REJECT: photoreal photo, live-action, flat 2D, letterbox bars, watermark, text, "
               "captions, signs, UI, logos, Orbit orange robot, DNA helix.")
# J5737 Chief literal schematic / anti-leakage instruction, VERBATIM.
CHIEF_SUFFIX = ("The supplied schematic specifies placement and contact only. Rebuild every shape as a finished premium "
                "3D cartoon scene in the supplied house style. Do not reproduce schematic lines, red or blue markings, "
                "circles, axes, borders, stick figures or flat diagram fills.")

# v03 guide-assisted wrapper: replaces BASE_STYLE_LOCK for guide-assisted rows only (wrapper in the row driver,
# not an edit to the shared base). Attachment order fixed: 1-2 = house-style refs, 3 = clean v03 guide.
GUIDED_STYLE_LOCK = (
    "THREE ATTACHED IMAGES. Images 1 and 2 are house-style references only: match their premium Animistry-class "
    "3D cartoon look, rounded stylised shapes, soft finished materials and warm sunlit cinematic light. "
    "Use images 1 and 2 for look only; do not copy their objects or layout. "
    "Image 3 is NOT a style reference: it is the placement, shape and contact schematic for this shot. "
    "Follow image 3 for where each object sits, its outline shape, its proportions and which parts touch; "
    "do not take any colour, line or drawing style from image 3.")

MON_GROUP = ("a bearded man in a wrapped turban and a loose robe SITS facing us, knees wide apart: his knee on the viewer's RIGHT "
             "is drawn up HIGH, rising behind the youth's ribcage and hanging arm, and his knee on the viewer's LEFT is clearly LOW, "
             "down near the slab's cut-off corner.")
MON_COLS = ("ONE single squat capital: a low, flat-sided horizontal stone block (octagonal in plan, straight vertical sides, no flare), "
            "wider than it is tall, its whole face covered in one dense continuous band of low carved oak-leaf relief that wraps both column "
            "tops together as one piece. Below it the shaft: two polished red-granite round columns fused into ONE solid double-barrelled "
            "shape, like a figure-8 in section, joined along their whole length with only a soft shaded groove where they meet; "
            "no dark line, no slit and no sky or background visible between them.")
MON_NEVER = ("Never two separate capitals, never a bell-shaped or flaring capital, never twin rounded capitals, no corner scrolls or volutes, "
             "no Corinthian or Ionic capital, never a gap or dark line between the two columns.")

ROWS = {
 "P4:08a": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, no text, no letters, no numbers, no watermark, 16:9. "
   "Morning in Boston Public Garden: a tree-lined gravel path leads to the Ether Monument, small in the centre of the frame with its whole "
   "height visible, framed by trees, lamp posts and low iron railings, a few distant strollers in period dress. Build the monument from the "
   "top down. 1) Crowning group in grey stone, one compact pyramid shape: " + MON_GROUP + " A limp, nearly nude youth with short curly hair "
   "KNEELS on the slab in the gap between the man's knees, in the centre of the group; the youth's body is upright but sagging backward "
   "against the man's chest, head dropped back toward the viewer's right, his head joined to his neck and shoulders in one continuous line, "
   "one arm hanging straight down over the man's raised right knee. The man looks down at him; one of the man's hands presses a small cloth "
   "flat against the youth's chest, touching it, and the man's other hand grips the youth's shoulder, touching it. The youth is vertical, "
   "never lying sideways across the man's lap; nobody stands, no hand floating in the air, the group is not mirrored. 2) Under the group, "
   "a flat grey stone slab with cut-off corners. 3) Directly under the slab, " + MON_COLS + " 4) A plain stone base with no inscriptions "
   "or reliefs. " + MON_NEVER + " All signs and paper blank and unlettered."),
 "P4:09a": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, no text, no letters, no numbers, no watermark, 16:9. "
   "Option B: close daylight shot from a low angle looking up at the top of the Ether Monument against blue sky, autumn leaves on branches "
   "in the corners. Render the sculpture as a premium stylised 3D cartoon stone carving from an animated film: softly simplified rounded "
   "forms, smooth matte grey stone; not a photograph. Build it from the top down. 1) Crowning group, one compact pyramid shape: " + MON_GROUP +
   " A limp, nearly nude youth with short curly hair KNEELS on the slab between the man's knees, at the centre of the group: his body runs "
   "downward from his head at upper right to his knees at the centre of the slab, torso upright but sagging back against the man's chest, "
   "head dropped back toward the viewer's right, his head joined to his neck and shoulders in one continuous line, one arm hanging straight "
   "down over the man's raised right knee. The man looks down; one of his hands presses a small cloth flat against the youth's chest, "
   "touching it, and his other hand grips the youth's shoulder, touching it. The youth never reclines sideways, his legs are never folded "
   "across the slab, nobody stands, no hand floating in the air, the group is not mirrored. 2) A flat grey slab with cut-off corners, its "
   "underside visible from this low angle. 3) Under it " + MON_COLS + " The columns run out of the bottom of the frame. " + MON_NEVER +
   " No inscriptions."),
 "P5:07b": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, rich period wood, brass and glass textures, no text, "
   "no letters, no numbers, no watermark, 16:9. Bright morning Victorian dispensary: on a wooden counter three identical Snow-type ether "
   "inhalers set out as three separate, well-spaced sets in a row, each set's parts clearly apart from its neighbour's, blank glass bottles "
   "on the shelves behind. Build each inhaler in this order. 1) Body: a plain upright cylinder of pale silvery nickel metal, about a hand "
   "tall and one and a half times as tall as it is wide, with thin brass rings at its base and shoulder. 2) Neck: on top, a short stack of "
   "metal rings stepping inward, ending in a BROAD OPEN round mouth more than half as wide as the body, left open and uncovered so the dark "
   "inside of the mouth shows. 3) Cover: standing on the counter beside each body, a separate DEEP CYLINDRICAL metal cover like a short "
   "closed tin, about two-thirds as wide as the body and at least half as tall as it is wide, standing CLOSED SIDE UP: its top is a solid, "
   "flat, shiny metal disc with no hole and no dark opening, and a small rim runs round its lower edge where it meets the counter; it is a "
   "closed cap, not a cup, not a flat disc or coin. 4) In front, a flexible hose about two bodies long, wrapped in tightly woven sage-green "
   "cord, lying in one smooth gentle curve with no kinks or sharp bends, with a short plain brass tube at BOTH ends, lying separately on the "
   "counter in front of its own body and not touching it, the hose taken apart from the inhaler for display. 5) At the hose's end, a small "
   "brass facepiece seen at a three-quarter angle: a squat four-sided pyramid with flat brass faces and straight edges (two of its flat "
   "faces visible), boxy and angular, not round, opening into a thick four-sided cushion pad of dark-green velvet. No hose or facepiece "
   "touching or overlapping the next set, no chain of joined inhalers, no narrow bottle necks, no round or trumpet-shaped or conical "
   "facepiece, no open cup-like cover, no flat lids, no gauges, dials, valves, taps or meters, no badges or plaques, no rubber or plastic "
   "masks. All labels and paper blank. Clear air: no smoke, steam, mist or visible vapour."),
 "P5:15a": ("Stylised 3D animated historical scene, Pixar-meets-Arcane painterly lighting, rich period wood, brass and glass textures, no text, "
   "no letters, no numbers, no watermark, 16:9. Sunlit Victorian hospital bench (no decade or city cue), window behind, a brass compound "
   "microscope at the far right end. Build the Lister carbolic spray at the near left in this order. 1) An upright cylindrical brass boiler "
   "on its flat base, about as tall as the microscope, a straight wooden handle sticking out sideways from its left side, a small square cap "
   "on top. 2) A smaller clear glass solution bottle standing on the same bench line, tucked tight against the boiler's right side and "
   "partly behind it, the two round vessels overlapping in depth so no bench or background shows between them. 3) ONE small brass nozzle "
   "body held in the air just above the bottle: a short straight metal steam pipe runs sideways from the top of the boiler and ends inside "
   "this nozzle body, and a thin straight tube rises vertically out of the bottle's neck and ends inside the same nozzle body; both feeds "
   "join inside that single nozzle, with no T-joint outside it. 4) A shallow white enamel tray with a few steel instruments sits on the "
   "bench to the right, below the nozzle. 5) The spray: a fine, narrow cone of faint straight lines that begins exactly at the tip of the "
   "nozzle, as a point touching the metal, and angles steeply down and to the right, landing on the tray's bed among the instruments; its "
   "left and right edges land a little inside the tray's left and right rims, so the whole spray stays within the tray, with clear air "
   "above and past the tray's right rim. No gap between the nozzle and the spray, no spray starting in empty air, no second spray, no "
   "rays or mist beyond the tray, no billowing cloud, no spherical boiler, no bent pipe dipping into the bottle, no gap between boiler and "
   "bottle. All labels and paper blank."),
}

def resolved(core_row):
    core = " ".join((core_row + " " + CHIEF_SUFFIX).split())
    return f"{GUIDED_STYLE_LOCK}\n{LANDSCAPE}\n{LOOK}\n{core}{CORE_TAIL}\n{HARD_REJECT}"

guides = json.load(open(sys.argv[3]))  # {file: sha256}
rows = []
for rid, p in ROWS.items():
    t = rid.replace(":", "_")
    full = resolved(p)
    rows.append(dict(row_id=rid, prompt=p, prompt_sha256=sha(p), prompt_v02_sha256=v02p[rid]["prompt_sha256"],
                     chief_suffix=CHIEF_SUFFIX, brief=p + " " + CHIEF_SUFFIX, brief_sha256=sha(p + " " + CHIEF_SUFFIX),
                     resolved_full_prompt=full, resolved_full_prompt_sha256=sha(full),
                     guide=f"{t}_guide_v03.png", guide_sha256=guides[f"{t}_guide_v03.png"],
                     clean_guide=f"{t}_guide_clean_v03.png", clean_guide_sha256=guides[f"{t}_guide_clean_v03.png"],
                     attachment_order=["04_sunny_window_v01.jpg (house style)", "10_mint_jar_v01.jpg (house style)", f"{t}_guide_clean_v03.png (placement/shape/contact schematic)"]))
doc = dict(job="J5893", producer="claudecode",
  status="PROPOSED v03 - for independent non-producer Chief review; no Create authorised; guides NOT to be attached to Flow until a Chief rules",
  revises="J5737 PROMPTS_v02.json (OWB PR1959 848565a16d, sha256 8e21836a)",
  ruling="OWB jobs/reviews/J5752/CHIEF_REVIEW.md + NEXT_GUIDES_BRIEF.md (gemini, 14 Dec 2026)",
  base_route_unchanged=dict(style_lock=BASE_STYLE_LOCK, landscape=LANDSCAPE, look=LOOK, core_tail=CORE_TAIL, hard_reject=HARD_REJECT,
    note="Shared base _mint_flow_v01_pass1.py / _flow_still_v01.py are NOT edited. A future guide-assisted driver must send resolved_full_prompt literally (its own wrapper), replacing only the STYLE LOCK line with guided_style_lock."),
  guided_style_lock=GUIDED_STYLE_LOCK, guided_style_lock_sha256=sha(GUIDED_STYLE_LOCK),
  chief_suffix_verbatim=CHIEF_SUFFIX, chief_suffix_sha256=sha(CHIEF_SUFFIX),
  resolved_layout="guided_style_lock \\n landscape \\n look \\n (prompt + ' ' + chief_suffix, whitespace-collapsed) + core_tail \\n hard_reject",
  wording_tension_for_chief="The verbatim J5737 suffix says the schematic 'specifies placement and contact only'; the new prefix names image 3 as the 'placement, shape and contact' schematic, as the J5752 brief asks. The suffix was kept verbatim as instructed; Chief may rule whether to add 'shape' to it.",
  rows=rows)
OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print(OUT, sha(OUT.read_bytes()))
