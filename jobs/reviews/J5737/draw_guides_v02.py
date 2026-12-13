#!/usr/bin/env python3
"""J5737 v02 of J5734: code-drawn geometry/composition guides for HOS 011 P4:08a P4:09a P5:07b P5:15a.

Pure vector drawing with PIL. No archive or generated pixels are read or pasted.
Proportions were measured by eye from the cached canonical sources
(DSC04197 a97f61e8..., L0058154 4d21dced..., M0003436 cd842561...) and the rejected v02
starts' composition; the numbers are written in this file so a reviewer can check them.

Each row yields two PNGs (1376x768, the v02 start size):
  <row>_guide_v02.png        labelled, for the Chief's review only
  <row>_guide_clean_v02.png  same lines, no lettering at all (internal geometry
                             reference only; not for Flow, never a film plate)
v02 corrections (J5734 Chief ruling, J5737): supporter's RAISED knee is on the VIEWER
RIGHT (viewer-left lower); cloth hand meets youth chest; supporting hand meets youth
shoulder; youth head joined to neck; Snow sets spaced apart with both brass hose ends;
Lister bottle touches boiler (no 15px gap); cone ends described as left/right tray bounds.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1376, 768
BG = (246, 242, 233)
INK = (40, 40, 40)
RED = (190, 40, 30)      # the corrected feature
BLUE = (30, 80, 170)     # measurements / axes
GREY = (150, 150, 150)   # context, kept from v02 composition
GREEN = (60, 120, 60)
FONT = ImageFont.load_default(size=17)
FONT_S = ImageFont.load_default(size=14)


class Guide:
    def __init__(self, labelled):
        self.labelled = labelled
        self.im = Image.new("RGB", (W, H), BG)
        self.d = ImageDraw.Draw(self.im)

    def text(self, xy, s, fill=INK, font=FONT):
        if self.labelled:
            self.d.text(xy, s, fill=fill, font=font)

    def callout(self, frm, to, s, fill=RED):
        """Leader line + label; omitted entirely in the clean version."""
        if not self.labelled:
            return
        self.d.line([frm, to], fill=fill, width=1)
        self.d.ellipse([to[0] - 3, to[1] - 3, to[0] + 3, to[1] + 3], fill=fill)
        self.d.text((frm[0] + 4, frm[1] - 9), s, fill=fill, font=FONT_S)

    def frame16x9(self):
        self.d.rectangle([0, 0, W - 1, H - 1], outline=GREY, width=2)


# ---------------------------------------------------------------- monument
# Group skeleton in normalised coordinates of the group's bounding box
# (0,0 top-left, 1,1 bottom-left of the slab top), measured on DSC04197:
# group box ~540 px wide x 815 px tall above a slab ~520 px wide.
MAN = {
    "turban": (0.42, 0.07), "head_r": 0.12, "beard": (0.46, 0.34),
    "l_shoulder": (0.15, 0.31), "r_shoulder": (0.66, 0.30),
    "hip": (0.28, 0.72),
    "l_knee": (0.02, 0.86),   # viewer-left knee LOWER (v02: was wrongly the high one)
    "l_foot": (0.08, 1.00),
    "r_knee": (0.82, 0.60),   # viewer-RIGHT knee RAISED (DSC04197), behind the youth's arm
    "r_foot": (0.92, 1.00),
    "cloth_hand": (0.60, 0.50),  # v02: ON the youth's chest point below (contact)
    "grip_hand": (0.86, 0.46),   # v02: ON the youth's shoulder point below (contact)
}
YOUTH = {
    "head": (0.90, 0.35), "head_r": 0.06,
    "neck": (0.88, 0.41), "shoulder": (0.86, 0.46),
    "chest": (0.62, 0.51), "hip": (0.52, 0.80),
    "knee": (0.50, 0.97), "foot": (0.70, 1.00),
    "arm_hand": (0.84, 0.70),   # limp arm hanging down over the man's raised right knee
}


def monument(g, cx, slab_top, group_w, shaft_len, perspective=0.0, show_base=True):
    """Draw slab, continuous capital, fused paired columns and group.

    Ratios from DSC04197: slab width = 0.96 x group width; slab depth 0.16 x slab width;
    capital band width 0.97 x slab width, height 0.33 x slab width;
    column pair width 0.64 x slab width (two equal touching cylinders, no gap);
    group height 1.51 x group width.
    """
    d = g.d
    gw = group_w
    gh = 1.51 * gw
    sw = 0.96 * gw
    sd = 0.16 * sw
    cap_w, cap_h = 0.97 * sw, 0.33 * sw
    pair_w = 0.64 * sw
    gx0, gy0 = cx - gw / 2, slab_top - gh

    def P(pt):
        return (gx0 + pt[0] * gw, gy0 + pt[1] * gh)

    # slab with chamfered corners (front face + top edge)
    c = 0.08 * sw
    x0, x1 = cx - sw / 2, cx + sw / 2
    top_off = sd * (0.5 + perspective)
    d.polygon([(x0 + c, slab_top - top_off * 0.2), (x1 - c, slab_top - top_off * 0.2),
               (x1, slab_top + sd * 0.25), (x1, slab_top + sd), (x0, slab_top + sd),
               (x0, slab_top + sd * 0.25)], outline=INK, fill=(225, 222, 214), width=3)
    if perspective > 0:  # low angle: underside of slab visible
        d.polygon([(x0, slab_top + sd), (x1, slab_top + sd),
                   (x1 - c, slab_top + sd + perspective * sd * 1.2),
                   (x0 + c, slab_top + sd + perspective * sd * 1.2)],
                  outline=INK, fill=(205, 202, 194), width=2)
    cy0 = slab_top + sd + perspective * sd * 1.2
    # ONE continuous capital band: a single bell-shaped outline spanning both columns
    bx0, bx1 = cx - cap_w / 2, cx + cap_w / 2
    by1 = cy0 + cap_h
    pts = [(bx0, cy0)]
    pts += [(bx1, cy0)]
    pts += [(cx + pair_w / 2 + 0.05 * sw, by1), (cx - pair_w / 2 - 0.05 * sw, by1)]
    d.polygon(pts, outline=RED, fill=(232, 225, 210), width=4)
    # leaf texture: overlapping scallop rows running unbroken across the whole band
    rows = 3
    for r in range(rows):
        yy = cy0 + (r + 0.5) * cap_h / rows
        frac = (yy - cy0) / cap_h
        lx0 = bx0 + frac * (bx0 - (cx - pair_w / 2 - 0.05 * sw)) * -1
        lx1 = bx1 - frac * (bx1 - (cx + pair_w / 2 + 0.05 * sw))
        step = cap_h / rows * 0.9
        x = lx0 + (r % 2) * step / 2
        while x + step <= lx1 + 1:
            d.arc([x, yy - step / 2, x + step, yy + step / 2], 200, 340, fill=RED, width=2)
            x += step
    # astragal ring under the band (one ring, both columns)
    d.rectangle([cx - pair_w / 2 - 0.03 * sw, by1, cx + pair_w / 2 + 0.03 * sw, by1 + 0.05 * sw],
                outline=INK, fill=(220, 215, 205), width=2)
    # fused paired columns: two equal cylinders touching along the centre line
    sy0, sy1 = by1 + 0.05 * sw, by1 + 0.05 * sw + shaft_len
    for k in (-1, 1):
        xa = cx if k == 1 else cx - pair_w / 2
        xb = cx + pair_w / 2 if k == 1 else cx
        d.rectangle([xa, sy0, xb, sy1], outline=INK, fill=(170, 95, 80), width=3)
        hl = xa + (xb - xa) * 0.3
        d.line([(hl, sy0 + 4), (hl, sy1 - 4)], fill=(215, 160, 145), width=3)
    d.line([(cx, sy0), (cx, sy1)], fill=INK, width=3)  # seam, no gap
    if show_base:
        d.rectangle([cx - pair_w * 0.75, sy1, cx + pair_w * 0.75, sy1 + 0.35 * sw],
                    outline=INK, fill=(214, 210, 200), width=3)
        d.rectangle([cx - pair_w * 0.95, sy1 + 0.35 * sw, cx + pair_w * 0.95, sy1 + 0.45 * sw],
                    outline=INK, fill=(204, 200, 190), width=3)

    # ---- the group
    lw = max(2, int(gw / 60))
    # compact pyramidal envelope
    d.polygon([P((0.40, 0.0)), P((0.98, 1.0)), P((0.0, 1.0))], outline=GREY, width=1)
    # man: drapery mass between and over the knees (lap), then torso, thighs, shins
    drape = [P((0.18, 0.62)), P(MAN["l_knee"]), P(MAN["l_foot"]), P(MAN["r_foot"]), P(MAN["r_knee"]), P((0.62, 0.62))]
    d.polygon(drape, outline=INK, fill=(222, 220, 214), width=max(1, lw - 1))
    torso = [P(MAN["l_shoulder"]), P(MAN["r_shoulder"]), P((0.64, 0.62)), P((0.18, 0.64))]
    d.polygon(torso, outline=INK, fill=(206, 204, 198), width=lw)
    thick = int(0.09 * gw)
    d.line([P((0.20, 0.64)), P(MAN["l_knee"])], fill=INK, width=thick + 2)
    d.line([P((0.20, 0.64)), P(MAN["l_knee"])], fill=(206, 204, 198), width=thick - 2)
    d.line([P(MAN["l_knee"]), P(MAN["l_foot"])], fill=INK, width=thick)
    d.line([P((0.58, 0.66)), P(MAN["r_knee"])], fill=INK, width=thick + 2)
    d.line([P((0.58, 0.66)), P(MAN["r_knee"])], fill=(206, 204, 198), width=thick - 2)
    d.line([P(MAN["r_knee"]), P(MAN["r_foot"])], fill=INK, width=thick)
    tx, ty = P(MAN["turban"])
    r = MAN["head_r"] * gw
    fx, fy = tx + 0.02 * gw, ty + 0.085 * gh
    d.ellipse([fx - r * 0.8, fy - r * 0.9, fx + r * 0.8, fy + r * 0.9], outline=INK, fill=(214, 212, 206), width=lw)
    d.ellipse([tx - r, ty - r * 0.7, tx + r, ty + r * 0.7], outline=INK, fill=(196, 194, 186), width=lw)
    bx, by = P(MAN["beard"])
    d.polygon([(fx - r * 0.7, fy + r * 0.3), (fx + r * 0.7, fy + r * 0.3), (bx, by + r * 0.6)],
              outline=INK, fill=(190, 188, 180), width=lw)
    d.line([(fx, fy + r * 0.2), (fx + r * 0.9, fy + r * 2.4)], fill=GREY, width=1)  # gaze down to youth
    # man's arms: cloth hand to chest, grip hand round to youth's shoulder
    d.line([P(MAN["l_shoulder"]), P((0.22, 0.50)), P(MAN["cloth_hand"])], fill=INK, width=thick - 4)
    d.line([P(MAN["r_shoulder"]), P((0.80, 0.40)), P(MAN["grip_hand"])], fill=INK, width=thick - 4)
    # youth: one continuous body line descending through the centre between the knees
    yl = lw + 2
    hx, hy = P(YOUTH["head"])
    yr = YOUTH["head_r"] * gw
    body = [P(YOUTH["head"]), P(YOUTH["neck"]), P(YOUTH["shoulder"]), P(YOUTH["chest"]), P(YOUTH["hip"]), P(YOUTH["knee"])]
    d.line(body, fill=RED, width=yl * 3, joint="curve")
    d.line([P(YOUTH["knee"]), P(YOUTH["foot"])], fill=RED, width=yl * 2)
    d.line([P(YOUTH["shoulder"]), P((0.86, 0.62)), P(YOUTH["arm_hand"])], fill=RED, width=yl)
    d.ellipse([hx - yr, hy - yr, hx + yr, hy + yr], outline=RED, fill=(240, 215, 205), width=lw)
    # v02 contacts drawn last so they sit ON the youth: cloth pad on chest, grip hand on shoulder
    cxh, cyh = P(MAN["cloth_hand"])
    d.rectangle([cxh - r * 0.38, cyh - r * 0.32, cxh + r * 0.38, cyh + r * 0.32], outline=INK, fill=BG, width=2)
    d.line([P((0.22, 0.50)), P(MAN["cloth_hand"])], fill=INK, width=thick - 4)
    gxh, gyh = P(MAN["grip_hand"])
    d.line([P((0.80, 0.40)), P(MAN["grip_hand"])], fill=INK, width=thick - 4)
    d.ellipse([gxh - r * 0.3, gyh - r * 0.3, gxh + r * 0.3, gyh + r * 0.3], outline=INK, fill=(206, 204, 198), width=2)
    return dict(P=P, gw=gw, gh=gh, sw=sw, cap=(bx0, cy0, bx1, by1), pair=(cx - pair_w / 2, sy0, cx + pair_w / 2, sy1),
                slab=(x0, slab_top, x1, slab_top + sd))


def g_p4_08a(g):
    d = g.d
    # v02 composition kept: gravel path converging to centre, trees framing, lamps, railings
    d.polygon([(250, H), (1150, H), (760, 590), (620, 590)], fill=(233, 226, 210), outline=GREY)
    for x in (0, 300, 1080, 1376):
        d.line([(x, 0), (x + (60 if x < 688 else -60), 560)], fill=GREY, width=18)
    d.ellipse([-150, -120, 520, 260], outline=GREY, width=2)
    d.ellipse([850, -120, 1530, 260], outline=GREY, width=2)
    for x in (185, 1205):
        d.line([(x, 290), (x, 630)], fill=GREY, width=5)
    d.line([(350, 545), (590, 545)], fill=GREY, width=2)
    d.line([(790, 545), (1030, 545)], fill=GREY, width=2)
    m = monument(g, cx=688, slab_top=300, group_w=150, shaft_len=150, show_base=True)
    g.text((18, 14), "J5737 guide v02 (J5734 fix) - HOS 011 P4:08a (distant Ether Monument, morning park). Internal geometry guide, not a film plate.", INK)
    g.text((18, 36), "Red = the corrected features. Grey = v02 composition kept (path, trees, lamps, railings).", INK)
    x0, y0, x1, y1 = m["cap"]
    g.callout((900, 300), (x1 - 10, (y0 + y1) / 2), "ONE continuous low foliate band wraps both column tops")
    px0, py0, px1, py1 = m["pair"]
    g.callout((900, 400), (688, (py0 + py1) / 2), "two red columns FUSED side by side: no gap, no second capital")
    P = m["P"]
    g.callout((850, 120), P(YOUTH["head"]), "youth's head tipped back to viewer-right")
    g.callout((850, 160), P(YOUTH["hip"]), "youth kneels upright, sagging back, between man's knees")
    g.callout((330, 120), P(MAN["l_knee"]), "man SEATED; viewer-LEFT knee LOWER")
    g.callout((850, 200), P(MAN["r_knee"]), "viewer-RIGHT knee RAISED (DSC04197)")
    g.callout((330, 170), P(MAN["cloth_hand"]), "cloth hand ON youth's chest")
    g.callout((850, 80), P(MAN["grip_hand"]), "supporting hand ON youth's shoulder; head joined to neck")
    g.text((18, H - 46), "Group height = 1.5 x its width; slab width ~ group width; capital band width ~ slab; column pair ~0.64 slab (DSC04197).", BLUE, FONT_S)
    g.text((18, H - 26), "Not a lap-reclining pose. Nobody stands. Shaft length below the capital is v02 framing, not a sourced proportion.", BLUE, FONT_S)


def g_p4_09a(g):
    d = g.d
    # option B: low-angle close, blue sky, autumn branches at both upper corners
    for (a, b) in [((0, 0), (420, 230)), ((960, 0), (1376, 260)), ((0, 380), (260, 768)), ((1100, 400), (1376, 768))]:
        d.ellipse([a[0] - 80, a[1] - 60, b[0], b[1]], outline=(200, 130, 60), width=2)
    m = monument(g, cx=640, slab_top=470, group_w=262, shaft_len=200, perspective=0.35, show_base=False)
    g.text((18, 14), "J5737 guide v02 (J5734 fix) - HOS 011 P4:09a (option B: close low angle, blue sky, autumn leaves). Internal guide, not a film plate.", INK)
    g.text((18, 36), "Red = corrected features. Columns run out of the bottom of frame; slab underside visible from the low angle.", INK)
    x0, y0, x1, y1 = m["cap"]
    g.callout((1010, 560), (x1 - 20, (y0 + y1) / 2), "ONE leaf band, both column tops; no bowl capitals")
    px0, py0, px1, py1 = m["pair"]
    g.callout((1010, 690), (688, py0 + 60), "fused pair: shared seam, no gap")
    P = m["P"]
    g.callout((1010, 200), P(YOUTH["head"]), "head back, viewer-right")
    g.callout((1010, 280), P(YOUTH["chest"]), "torso upright, back on man's chest; cloth ON chest")
    g.callout((1010, 240), P(MAN["grip_hand"]), "supporting hand ON youth's shoulder")
    g.callout((1010, 320), P(MAN["r_knee"]), "man's viewer-RIGHT knee RAISED")
    g.callout((1010, 360), P(YOUTH["knee"]), "knees down on the slab at centre")
    g.callout((160, 300), P(MAN["l_knee"]), "seated man, viewer-LEFT knee LOWER")
    g.callout((160, 200), P(MAN["turban"]), "turban; looks down at youth")
    g.text((18, H - 26), "Youth DESCENDS through the centre between the knees (head up-right -> knees centre). Not lying sideways across the slab.", BLUE, FONT_S)


def g_p5_07b(g):
    d = g.d
    # shelf/table line and back wall shelves (v02 dispensary composition kept)
    d.line([(0, 520), (W, 470)], fill=GREY, width=3)
    for y in (90, 210):
        d.line([(0, y), (330, y)], fill=GREY, width=2)
    d.rectangle([590, 0, 810, 320], outline=GREY, width=2)
    # three identical inhalers; ratios from L0058154:
    # body h = 1.5 x body w; open mouth tube w = 0.56 body w, h = 0.48 body w;
    # ring stack between shoulder and mouth h = 0.25 body w, steps from 0.96 to 0.73 body w;
    # cover: dia 0.69 body w, depth 0.55 x its dia, rim lip at its open (lower) edge.
    # v02 (J5737): three SEPARATE sets, each spans cx-0.95bw .. cx+1.3bw+78; 60px+ clear gap
    # between one set's facepiece and the next set's hose. Hose lies apart from the body
    # (disassembled display, Chief choice), with a brass end tube at BOTH ends.
    bw = 100
    for i, cx in enumerate((250, 625, 1000)):
        base = 560 - i * 10
        top = base - 1.5 * bw
        d.rectangle([cx - bw / 2, top, cx + bw / 2, base], outline=INK, fill=(214, 214, 210), width=3)
        for yy in (base - 8, top + 8):
            d.rectangle([cx - bw / 2 - 3, yy - 5, cx + bw / 2 + 3, yy + 5], outline=INK, fill=(214, 186, 110), width=2)
        # stepped ring stack
        y = top
        for k, frac in enumerate((0.96, 0.88, 0.80, 0.73)):
            h = 0.25 * bw / 4
            d.rectangle([cx - frac * bw / 2, y - h, cx + frac * bw / 2, y], outline=RED, fill=(220, 220, 214), width=2)
            y -= h
        # broad OPEN mouth tube
        mw, mh = 0.56 * bw, 0.48 * bw
        d.rectangle([cx - mw / 2, y - mh, cx + mw / 2, y], outline=RED, fill=(226, 226, 220), width=3)
        d.ellipse([cx - mw / 2, y - mh - 9, cx + mw / 2, y - mh + 9], outline=RED, fill=(60, 60, 60), width=3)
        # deep cylindrical cover standing beside it, open side down
        cd = 0.69 * bw
        dep = 0.55 * cd
        ccx, cb = cx + bw / 2 + cd / 2 + 18, base - 4
        d.rectangle([ccx - cd / 2, cb - dep, ccx + cd / 2, cb], outline=RED, fill=(220, 220, 214), width=3)
        d.ellipse([ccx - cd / 2, cb - dep - 9, ccx + cd / 2, cb - dep + 9], outline=RED, fill=(232, 232, 226), width=3)
        d.rectangle([ccx - cd / 2 - 3, cb - 8, ccx + cd / 2 + 3, cb], outline=RED, fill=(214, 186, 110), width=2)
        # woven hose loop in front, brass ferrules, four-sided velvet-rimmed facepiece
        hx0, hy0 = cx - bw / 2 + 10, base + 40
        pts = [(hx0, hy0), (cx - bw * 0.85, base + 80), (cx, base + 105), (cx + bw * 0.9, base + 90), (cx + bw * 1.3, base + 60)]
        d.line(pts, fill=(120, 150, 100), width=16, joint="curve")
        for k in range(len(pts) - 1):
            ax, ay = pts[k]; bx_, by_ = pts[k + 1]
            for t in range(0, 10):
                tx = ax + (bx_ - ax) * t / 10; ty = ay + (by_ - ay) * t / 10
                d.line([(tx - 3, ty - 7), (tx + 3, ty + 7)], fill=(80, 105, 70), width=1)
        # brass end tube at the FREE body end of the hose (lies apart from the body)
        sx, sy = pts[0]
        d.polygon([(sx - 4, sy - 22), (sx + 10, sy - 26), (sx + 18, sy + 2), (sx + 4, sy + 6)], outline=INK, fill=(214, 186, 110), width=2)
        ex, ey = pts[-1]
        d.rectangle([ex - 2, ey - 9, ex + 22, ey + 9], outline=INK, fill=(214, 186, 110), width=2)
        d.polygon([(ex + 22, ey - 9), (ex + 70, ey - 32), (ex + 70, ey + 32), (ex + 22, ey + 9)], outline=INK, fill=(214, 186, 110), width=2)
        d.rectangle([ex + 66, ey - 34, ex + 78, ey + 34], outline=INK, fill=(40, 90, 50), width=2)
    g.text((18, 14), "J5737 guide v02 (J5734 fix) - HOS 011 P5:07b (three Snow-type inhalers, Victorian dispensary). Internal guide, not a film plate.", INK)
    g.text((18, 36), "v02: three separate sets spaced apart; hose separate from body with brass tubes at BOTH ends. Neck and cover as v01.", INK)
    g.callout((40, 170), (250 - 0.28 * 100, 560 - 150 - 25 - 48), "open round mouth, ~0.56 x body width")
    g.callout((40, 200), (250 - 0.45 * 100, 560 - 150 - 12), "stepped rings shoulder -> mouth")
    g.callout((830, 300), (250 + 50 + 35 + 18, 560 - 4 - 30), "cover: dia ~0.7 body, depth ~0.55 dia, open side down")
    g.callout((40, 720), (250 - 50 + 10 + 7, 560 + 40 - 10), "brass end tube, body end (hose lies apart from body)")
    g.callout((900, 720), (1000 + 130 + 70, 540 + 60), "brass end tube + padded four-sided facepiece")
    g.callout((520, 650), (496, 615), "clear gap: each set separate, nothing joins its neighbour")
    g.text((18, H - 26), "Body height ~1.5 x width; plain metal: no gauges, dials, taps, badges or lettering. Clear air (J5684).", BLUE, FONT_S)


def g_p5_15a(g):
    d = g.d
    # v02 composition kept: window, bench, microscope right, tray centre-right
    d.rectangle([270, 0, 745, 345], outline=GREY, width=2)
    d.line([(0, 560), (W, 530)], fill=GREY, width=3)
    d.line([(1100, 520), (1250, 520)], fill=GREY, width=4)
    d.line([(1170, 520), (1210, 130)], fill=GREY, width=14)
    d.ellipse([1150, 280, 1230, 330], outline=GREY, width=2)
    # boiler (upright cylinder, side handle, square cap)
    d.rectangle([340, 305, 485, 640], outline=INK, fill=(196, 160, 100), width=3)
    d.rectangle([150, 380, 340, 412], outline=INK, fill=(150, 100, 60), width=3)
    d.rectangle([378, 245, 445, 305], outline=INK, fill=(196, 160, 100), width=3)
    # solution bottle touching boiler, right side
    d.rectangle([485, 410, 595, 630], outline=INK, fill=(230, 238, 240), width=3)  # v02: shares boiler edge x485
    d.rectangle([515, 392, 565, 410], outline=INK, fill=(230, 238, 240), width=2)
    # ONE nozzle; both feeds meet in it
    NOZ = (600, 270)  # tip: single spray origin
    d.line([(445, 268), (560, 268)], fill=RED, width=6)          # steam pipe from boiler top
    d.line([(555, 395), (555, 276)], fill=RED, width=4)          # solution tube up out of bottle
    d.polygon([(555, 258), (590, 262), (NOZ[0], 270), (590, 278), (555, 282)], outline=RED, fill=(214, 186, 110), width=3)
    # tray (target)
    TRAY = (735, 548, 1115, 625)
    d.rectangle(TRAY, outline=INK, fill=(246, 246, 246), width=3)
    TARGET = ((TRAY[0] + TRAY[2]) / 2, TRAY[1] + 8)
    # connected cone: apex AT the nozzle tip, axis to the tray centre, edges land on tray lips
    left_b, right_b = (TRAY[0] + 15, TRAY[1] + 4), (TRAY[2] - 15, TRAY[1] + 4)  # left/right tray bounds in 2D projection
    d.polygon([NOZ, left_b, right_b], fill=(250, 225, 220))
    for t in range(0, 11):
        ex = left_b[0] + (right_b[0] - left_b[0]) * t / 10
        d.line([NOZ, (ex, left_b[1])], fill=RED, width=1)
    d.line([NOZ, left_b], fill=RED, width=3)
    d.line([NOZ, right_b], fill=RED, width=3)
    d.line([NOZ, TARGET], fill=BLUE, width=2)
    d.ellipse([NOZ[0] - 7, NOZ[1] - 7, NOZ[0] + 7, NOZ[1] + 7], outline=BLUE, width=3)
    d.ellipse([TARGET[0] - 7, TARGET[1] - 7, TARGET[0] + 7, TARGET[1] + 7], outline=BLUE, width=3)
    ang_l = math.degrees(math.atan2(left_b[1] - NOZ[1], left_b[0] - NOZ[0]))
    ang_r = math.degrees(math.atan2(right_b[1] - NOZ[1], right_b[0] - NOZ[0]))
    g.text((18, 14), "J5737 guide v02 (J5734 fix) - HOS 011 P5:15a (Lister carbolic spray, Victorian bench). Internal guide, not a film plate.", INK)
    g.text((18, 36), "Red = corrected features: both vessels feed ONE nozzle; the spray cone starts AT its tip and lands on the tray.", INK)
    g.callout((620, 150), NOZ, "ORIGIN: nozzle tip (600,270), the only start of the spray")
    g.callout((620, 190), (500, 268), "steam pipe from boiler top")
    g.callout((620, 230), (555, 340), "solution tube rises from bottle into the same nozzle")
    g.callout((700, 680), TARGET, "TARGET: tray centre (925,556); cone edges end at LEFT + RIGHT tray bounds (2D)")
    g.callout((40, 690), (485, 500), "bottle touches boiler: shared edge x485, no gap")
    g.text((18, H - 46), f"Cone edges {ang_l:.0f} and {ang_r:.0f} deg below horizontal (composition choice, not a measured historical spray angle). No rays beyond the tray.", BLUE, FONT_S)
    g.text((18, H - 26), "Boiler upright, side handle, square cap; bottle touching it (M0003436 arrangement). Microscope kept; no decade/city cue.", BLUE, FONT_S)
    return {"origin": NOZ, "target": TARGET, "edge_deg": (round(ang_l, 1), round(ang_r, 1))}


ROWS = {"P4_08a": g_p4_08a, "P4_09a": g_p4_09a, "P5_07b": g_p5_07b, "P5_15a": g_p5_15a}

if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for row, fn in ROWS.items():
        for labelled, suffix in ((True, "guide_v02"), (False, "guide_clean_v02")):
            g = Guide(labelled)
            g.frame16x9()
            info = fn(g)
            g.im.save(out / f"{row}_{suffix}.png", optimize=True)
            if info and labelled:
                print(row, info)
