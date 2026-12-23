#!/usr/bin/env python3
"""J5893 v03 of J5737/J5734: code-drawn geometry/composition guides for HOS 011 P4:08a P4:09a P5:07b P5:15a.

Pure vector drawing with PIL. No archive or generated pixels are read or pasted.
Proportions were measured by eye from the cached canonical sources
(DSC04197 a97f61e8..., L0058154 4d21dced..., M0003436 cd842561...) and the rejected v02
starts' composition; the numbers are written in this file so a reviewer can check them.

Each row yields two PNGs (1376x768):
  <row>_guide_v03.png        labelled, for the Chief's review only
  <row>_guide_clean_v03.png  same lines, no lettering at all (internal geometry
                             reference only; not for Flow, never a film plate)
v03 corrections (J5752 Chief ruling, J5893): monument columns are ONE fused figure-8
silhouette with only a soft shaded crease (no dark divider, no gap); capital is ONE squat
chamfered frieze block of continuous low leaf relief (no flare/bells/volutes); viewer-RIGHT
knee clearly high (behind youth's ribcage), viewer-LEFT knee clearly low by the slab.
Snow covers closed-top-up (solid flat top disc, no dark opening, rim at lower edge);
facepiece a 3/4 boxy four-sided brass pyramid with a thick dark-green four-sided pad; hose
a smooth Bezier cord apart from its body, ferrules both ends, >=75 px between sets.
Lister bottle nested against the boiler flank on the same base line; steam pipe and siphon
tube both end inside one nozzle body; tighter, steeper cone landing inside the tray, inset
~10% from both rims.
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
    "l_knee": (0.03, 0.93),   # v03: viewer-LEFT knee clearly LOW, down by the chamfered slab
    "l_foot": (0.08, 1.00),
    "r_knee": (0.80, 0.50),   # v03: viewer-RIGHT knee clearly HIGH, up behind youth's ribcage/hanging arm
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
    # v03 ONE squat chamfered (octagonal-section) frieze block, NO flare: straight vertical
    # sides, height 0.18 x slab width, wrapping both fused column tops; dense continuous low
    # leaf relief in staggered rows running unbroken across the whole block (no bells, no volutes)
    cap_h = 0.18 * sw
    bx0, bx1 = cx - cap_w / 2, cx + cap_w / 2
    by1 = cy0 + cap_h
    ch = 0.06 * sw
    d.polygon([(bx0 + ch, cy0), (bx1 - ch, cy0), (bx1, cy0 + ch * 0.6), (bx1, by1 - ch * 0.6),
               (bx1 - ch, by1), (bx0 + ch, by1), (bx0, by1 - ch * 0.6), (bx0, cy0 + ch * 0.6)],
              outline=RED, fill=(232, 225, 210), width=4)
    for xe in (bx0 + ch, bx1 - ch):  # chamfer facet edges (octagonal block)
        d.line([(xe, cy0), (xe, by1)], fill=(190, 150, 140), width=1)
    rows = 3
    step = max(5.0, cap_h / rows * 0.95)
    for r in range(rows):
        yy = cy0 + (r + 0.5) * cap_h / rows
        x = bx0 + 2 + (r % 2) * step / 2
        while x + step <= bx1 - 1:
            d.arc([x, yy - step / 2, x + step, yy + step / 2], 200, 340, fill=RED, width=2)
            x += step
    # v03 ONE fused figure-8 / double-barrelled red-granite silhouette: a single outline,
    # two rounded lobes merging at a shallow waist; only a soft shaded crease inside
    sy0, sy1 = by1, by1 + shaft_len
    hw = pair_w / 2
    waist = 0.10 * pair_w
    outline_pts = []
    # one closed outline with straight outer sides and flat top/bottom: no notch, no gap,
    # no background anywhere between the two barrels
    outline_pts += [(cx - hw, sy0), (cx + hw, sy0), (cx + hw, sy1), (cx - hw, sy1)]
    d.polygon(outline_pts, outline=INK, fill=(170, 95, 80), width=3)
    # rounded shading on each lobe (lighter centre-left of each barrel)
    for k in (-1, 1):
        lc = cx + k * hw / 2
        for j, col in enumerate(((180, 108, 92), (192, 122, 106), (206, 142, 126))):
            wj = hw * (0.70 - 0.2 * j)
            d.rectangle([lc - wj / 2 - hw * 0.08, sy0 + 5, lc + wj / 2 - hw * 0.08, sy1 - 5], fill=col)
    # soft shaded flute crease: a mid-tone band, never black, never background colour
    for j, col in enumerate(((158, 86, 72), (150, 80, 66))):
        cw = waist * (0.9 - 0.4 * j)
        d.rectangle([cx - cw / 2, sy0 + 7, cx + cw / 2, sy1 - 7], fill=col)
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
    g.text((18, 14), "J5893 guide v03 (J5752 fix) - HOS 011 P4:08a (distant Ether Monument, morning park). Internal geometry guide, not a film plate.", INK)
    g.text((18, 36), "Red = corrected features. Grey = composition kept (path, trees, lamps, railings).", INK)
    x0, y0, x1, y1 = m["cap"]
    g.callout((800, 300), (x1 - 10, (y0 + y1) / 2), "ONE squat flat-sided frieze block, low leaf relief; no flare/bells/volutes")
    px0, py0, px1, py1 = m["pair"]
    g.callout((800, 400), ((px0 + px1) / 2, (py0 + py1) / 2), "ONE fused double-barrel granite shape: soft crease, no gap")
    P = m["P"]
    g.callout((850, 120), P(YOUTH["head"]), "youth's head tipped back to viewer-right")
    g.callout((850, 160), P(YOUTH["hip"]), "youth kneels upright, sagging back, between man's knees")
    g.callout((330, 120), P(MAN["l_knee"]), "man SEATED; viewer-LEFT knee clearly LOW, by the slab")
    g.callout((850, 200), P(MAN["r_knee"]), "viewer-RIGHT knee clearly HIGH, behind youth's ribs/arm (DSC04197)")
    g.callout((330, 170), P(MAN["cloth_hand"]), "cloth hand ON youth's chest")
    g.callout((850, 80), P(MAN["grip_hand"]), "supporting hand ON youth's shoulder; head joined to neck")
    g.text((18, H - 46), "Group height = 1.5 x its width; slab width ~ group width; frieze block width ~ slab, height ~0.18 slab; fused column pair ~0.64 slab (DSC04197).", BLUE, FONT_S)
    g.text((18, H - 26), "Not a lap-reclining pose. Nobody stands. Shaft length below the capital is framing, not a sourced proportion.", BLUE, FONT_S)


def g_p4_09a(g):
    d = g.d
    # option B: low-angle close, blue sky, autumn branches at both upper corners
    for (a, b) in [((0, 0), (420, 230)), ((960, 0), (1376, 260)), ((0, 380), (260, 768)), ((1100, 400), (1376, 768))]:
        d.ellipse([a[0] - 80, a[1] - 60, b[0], b[1]], outline=(200, 130, 60), width=2)
    m = monument(g, cx=640, slab_top=470, group_w=262, shaft_len=200, perspective=0.35, show_base=False)
    g.text((18, 14), "J5893 guide v03 (J5752 fix) - HOS 011 P4:09a (option B: close low angle, blue sky, autumn leaves). Internal guide, not a film plate.", INK)
    g.text((18, 36), "Red = corrected features. Columns run out of the bottom of frame; slab underside visible from the low angle.", INK)
    x0, y0, x1, y1 = m["cap"]
    g.callout((900, 560), (x1 - 20, (y0 + y1) / 2), "ONE squat frieze block on both tops; no bells, no volutes")
    px0, py0, px1, py1 = m["pair"]
    g.callout((900, 690), ((px0 + px1) / 2, py0 + 60), "ONE fused double-barrel shape: soft crease, no gap")
    P = m["P"]
    g.callout((1010, 200), P(YOUTH["head"]), "head back, viewer-right")
    g.callout((1010, 280), P(YOUTH["chest"]), "torso upright, back on man's chest; cloth ON chest")
    g.callout((1010, 240), P(MAN["grip_hand"]), "supporting hand ON youth's shoulder")
    g.callout((1010, 320), P(MAN["r_knee"]), "viewer-RIGHT knee clearly HIGH, behind ribs")
    g.callout((1010, 360), P(YOUTH["knee"]), "knees down on the slab at centre")
    g.callout((160, 300), P(MAN["l_knee"]), "seated man, viewer-LEFT knee clearly LOW")
    g.callout((160, 200), P(MAN["turban"]), "turban; looks down at youth")
    g.text((18, H - 26), "Youth DESCENDS through the centre between the knees (head up-right -> knees centre). Not lying sideways across the slab.", BLUE, FONT_S)


def bezier(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out


def snow_set(d, cx, base, bw=100):
    """One disassembled Snow-type inhaler set; returns its x-extent (min, max)."""
    xs = []
    top = base - 1.5 * bw
    e = 0.12 * bw  # ellipse half-height for 3/4 view
    # body: plain nickel cylinder with brass rings
    d.rectangle([cx - bw / 2, top, cx + bw / 2, base], outline=INK, fill=(214, 214, 210), width=3)
    d.chord([cx - bw / 2, base - e, cx + bw / 2, base + e], 0, 180, outline=INK, fill=(214, 214, 210), width=3)
    for yy in (base - 8, top + 8):
        d.rectangle([cx - bw / 2 - 3, yy - 5, cx + bw / 2 + 3, yy + 5], outline=INK, fill=(214, 186, 110), width=2)
    xs += [cx - bw / 2 - 3, cx + bw / 2 + 3]
    # stepped ring stack (as v02)
    y = top
    for frac in (0.96, 0.88, 0.80, 0.73):
        h = 0.25 * bw / 4
        d.rectangle([cx - frac * bw / 2, y - h, cx + frac * bw / 2, y], outline=RED, fill=(220, 220, 214), width=2)
        y -= h
    # broad OPEN mouth tube: dark opening ON THE BODY only
    mw, mh = 0.56 * bw, 0.48 * bw
    d.rectangle([cx - mw / 2, y - mh, cx + mw / 2, y], outline=RED, fill=(226, 226, 220), width=3)
    d.ellipse([cx - mw / 2, y - mh - 9, cx + mw / 2, y - mh + 9], outline=RED, fill=(60, 60, 60), width=3)
    # v03 cover: deep cylinder standing CLOSED-TOP-UP: solid flat light metal top disc (no dark
    # opening, no red ellipse), straight sides, small rim at the LOWER edge; depth 0.55 x dia
    cd = 0.69 * bw
    dep = 0.55 * cd
    ccx, cb = cx + bw / 2 + cd / 2 + 18, base - 4
    d.rectangle([ccx - cd / 2, cb - dep, ccx + cd / 2, cb], outline=INK, fill=(206, 206, 200), width=3)
    d.chord([ccx - cd / 2 - 3, cb - 8, ccx + cd / 2 + 3, cb + 8], 0, 180, outline=INK, fill=(214, 186, 110), width=2)
    d.rectangle([ccx - cd / 2 - 3, cb - 8, ccx + cd / 2 + 3, cb], outline=INK, fill=(214, 186, 110), width=2)
    d.ellipse([ccx - cd / 2, cb - dep - 8, ccx + cd / 2, cb - dep + 8], outline=INK, fill=(238, 238, 232), width=3)
    d.ellipse([ccx - cd / 4, cb - dep - 4, ccx + cd / 8, cb - dep + 2], fill=(250, 250, 246))  # sheen on the closed top
    xs += [ccx - cd / 2 - 3, ccx + cd / 2 + 3]
    # v03 hose: one smooth Bezier cord lying apart from the body, brass ferrule at both ends
    p0 = (cx - bw / 2 - 5, base + 42)
    p3 = (cx + bw * 1.05, base + 66)
    pts = bezier(p0, (cx - bw * 0.9, base + 110), (cx + bw * 0.3, base + 125), p3)
    d.line(pts, fill=(120, 150, 100), width=16, joint="curve")
    for k in range(0, len(pts) - 1, 2):
        (ax, ay), (bx_, by_) = pts[k], pts[k + 1]
        d.line([(ax - 3, ay - 7), (ax + 3, ay + 7)], fill=(80, 105, 70), width=1)
    sx, sy = pts[0]
    d.polygon([(sx - 20, sy - 6), (sx + 2, sy - 10), (sx + 6, sy + 8), (sx - 16, sy + 12)], outline=INK, fill=(214, 186, 110), width=2)
    xs += [sx - 20]
    ex, ey = pts[-1]
    d.rectangle([ex - 2, ey - 9, ex + 20, ey + 9], outline=INK, fill=(214, 186, 110), width=2)
    # v03 facepiece: 3/4 view squat four-sided brass pyramid (two visible flat faces, a ridge
    # edge between them) opening to a thick dark-green four-sided cushion pad
    nx, ny = ex + 20, ey             # narrow neck where the ferrule joins
    # mouth quadrilateral seen from above-left: A front-top, B back-top (higher), C back-bottom, D front-bottom
    A = (ex + 64, ey - 18)
    B = (ex + 90, ey - 46)
    C = (ex + 90, ey + 10)
    D = (ex + 64, ey + 36)
    # thick four-sided dark-green velvet pad: a rim band ~12 px deep sitting on the mouth
    pad = 12
    Ap, Bp, Cp, Dp = [(p[0] + pad, p[1]) for p in (A, B, C, D)]
    d.polygon([A, B, Bp, Cp, Dp, D], outline=INK, fill=(30, 72, 40), width=2)      # pad outer side
    d.polygon([Ap, Bp, Cp, Dp], outline=INK, fill=(42, 96, 54), width=3)          # pad face
    d.polygon([(Ap[0] + 4, Ap[1] + 7), (Bp[0] - 3, Bp[1] + 9), (Cp[0] - 3, Cp[1] - 8), (Dp[0] + 4, Dp[1] - 7)],
              outline=(18, 46, 26), fill=(26, 62, 36), width=2)                    # recess inside the pad
    # brass pyramid: top face (mid tone) and front face (lit), ridge edge between them
    d.polygon([(nx, ny - 7), B, A], outline=INK, fill=(196, 164, 90), width=2)
    d.polygon([(nx, ny - 7), A, D, (nx, ny + 7)], outline=INK, fill=(234, 206, 126), width=2)
    d.line([(nx, ny - 7), A], fill=INK, width=3)
    B, C = Bp, Cp
    xs += [B[0] + 3, C[0] + 3]
    return min(xs), max(xs), dict(cover=(ccx, cb - dep), neck=(nx, ny), pad=C, hose_mid=pts[len(pts) // 2],
                                  hose_start=pts[0], mouth=(cx, y - mh))


def g_p5_07b(g):
    d = g.d
    # shelf/table line and back wall shelves (dispensary composition kept)
    d.line([(0, 520), (W, 470)], fill=GREY, width=3)
    for y in (90, 210):
        d.line([(0, y), (330, y)], fill=GREY, width=2)
    d.rectangle([590, 0, 810, 320], outline=GREY, width=2)
    # ratios from L0058154 (as v02): body h = 1.5 x w; mouth 0.56 w; cover dia 0.69 w, depth 0.55 dia
    ext, info = [], []
    for i, cx in enumerate((215, 625, 1035)):
        lo, hi, inf = snow_set(d, cx, 560 - i * 10)
        ext.append((lo, hi)); info.append(inf)
    gaps = [round(ext[i + 1][0] - ext[i][1]) for i in range(2)]
    assert min(gaps) >= 75, gaps
    assert ext[-1][1] < W - 10 and ext[0][0] > 10, ext
    i0 = info[0]
    g.text((18, 14), "J5893 guide v03 (J5752 fix) - HOS 011 P5:07b (three Snow-type inhalers, Victorian dispensary). Internal guide, not a film plate.", INK)
    g.text((18, 36), "v03: covers CLOSED-TOP-UP; facepiece a boxy four-sided brass pyramid + thick green pad; hose a smooth curve. Sets >=75 px apart.", INK)
    g.callout((40, 170), i0["mouth"], "open dark mouth ON THE BODY, ~0.56 x body width")
    g.callout((40, 250), i0["cover"], "cover CLOSED-TOP-UP: solid flat metal top, no opening; rim at lower edge; depth ~0.55 dia")
    g.callout((40, 690), i0["hose_start"], "brass ferrule, body end (hose lies apart from body)")
    g.callout((300, 700), i0["hose_mid"], "hose: one smooth curve, no kinks")
    g.callout((560, 300), i0["neck"], "brass ferrule + facepiece neck")
    g.callout((560, 340), i0["pad"], "squat four-sided brass pyramid, 2 flat faces seen; thick four-sided dark-green pad")
    g.text((18, H - 46), f"Clear gaps between sets: {gaps[0]} px and {gaps[1]} px (>=75). Nothing joins its neighbour.", BLUE, FONT_S)
    g.text((18, H - 26), "Body height ~1.5 x width; plain metal: no gauges, dials, taps, badges or lettering. Clear air (J5684).", BLUE, FONT_S)
    return {"set_gaps_px": gaps, "set_extents": [(round(a), round(b)) for a, b in ext]}


def g_p5_15a(g):
    d = g.d
    # composition kept: window, bench, microscope far right, tray centre-right
    d.rectangle([270, 0, 745, 345], outline=GREY, width=2)
    d.line([(0, 655), (W, 640)], fill=GREY, width=3)
    d.line([(1120, 640), (1270, 640)], fill=GREY, width=4)
    d.line([(1190, 640), (1230, 250)], fill=GREY, width=14)
    d.ellipse([1170, 400, 1250, 450], outline=GREY, width=2)
    BASE = 640  # boiler and bottle stand on the same base line (zero vertical gap)
    e = 14
    # v03 solution bottle drawn FIRST, its left side tucked behind the boiler's right flank
    bt0, bt1 = 455, 575
    d.rectangle([bt0, 420, bt1, BASE], outline=INK, fill=(230, 238, 240), width=3)
    d.chord([bt0, BASE - e, bt1, BASE + e], 0, 180, outline=INK, fill=(230, 238, 240), width=3)
    d.ellipse([bt0, 420 - e, bt1, 420 + e], outline=INK, fill=(238, 244, 246), width=3)
    d.rectangle([510, 395, 545, 420], outline=INK, fill=(230, 238, 240), width=2)  # bottle neck
    # boiler: upright brass cylinder in front, overlapping the bottle by 30 px (x455..485)
    d.rectangle([340, 305, 485, BASE], outline=INK, fill=(196, 160, 100), width=3)
    d.chord([340, BASE - e, 485, BASE + e], 0, 180, outline=INK, fill=(196, 160, 100), width=3)
    d.ellipse([340, 305 - e, 485, 305 + e], outline=INK, fill=(214, 180, 118), width=3)
    d.rectangle([150, 400, 340, 432], outline=INK, fill=(150, 100, 60), width=3)    # wooden handle
    d.rectangle([380, 250, 445, 300], outline=INK, fill=(196, 160, 100), width=3)    # square cap
    # ONE nozzle body; both feeds END INSIDE it
    NB = (506, 250, 566, 292)    # nozzle body box, directly above the bottle neck
    TIP = (592, 272)             # nozzle tip: single spray origin
    d.line([(445, 268), (NB[0] + 20, 268)], fill=RED, width=7)   # steam pipe runs straight into the body
    d.line([(528, 400), (528, 280)], fill=RED, width=4)           # siphon rises vertically from the bottle neck into the body
    d.rounded_rectangle(NB, radius=8, outline=RED, fill=(214, 186, 110), width=3)
    d.polygon([(NB[2], 262), TIP, (NB[2], 286)], outline=RED, fill=(214, 186, 110), width=3)
    # tray: shallow white enamel tray, interior bed shown inside the rim
    TRAY = (680, 610, 1060, 662)
    d.rounded_rectangle(TRAY, radius=10, outline=INK, fill=(246, 246, 246), width=3)
    tw = TRAY[2] - TRAY[0]
    inset = 0.10 * tw
    bed_y = TRAY[1] + 20
    d.rectangle([TRAY[0] + 12, TRAY[1] + 10, TRAY[2] - 12, TRAY[3] - 10], outline=GREY, width=1)
    for x0_ in (760, 850, 940):  # instruments on the bed
        d.line([(x0_, bed_y + 6), (x0_ + 60, bed_y + 2)], fill=(120, 120, 130), width=3)
    left_b, right_b = (TRAY[0] + inset, bed_y), (TRAY[2] - inset, bed_y)
    TARGET = ((left_b[0] + right_b[0]) / 2, bed_y)
    d.polygon([TIP, left_b, right_b], fill=(250, 225, 220))
    for t in range(0, 11):
        ex = left_b[0] + (right_b[0] - left_b[0]) * t / 10
        d.line([TIP, (ex, bed_y)], fill=RED, width=1)
    d.line([TIP, left_b], fill=RED, width=3)
    d.line([TIP, right_b], fill=RED, width=3)
    d.line([TIP, TARGET], fill=BLUE, width=2)
    d.ellipse([TIP[0] - 7, TIP[1] - 7, TIP[0] + 7, TIP[1] + 7], outline=BLUE, width=3)
    d.ellipse([TARGET[0] - 7, TARGET[1] - 7, TARGET[0] + 7, TARGET[1] + 7], outline=BLUE, width=3)
    ang_l = math.degrees(math.atan2(left_b[1] - TIP[1], left_b[0] - TIP[0]))
    ang_r = math.degrees(math.atan2(right_b[1] - TIP[1], right_b[0] - TIP[0]))
    g.text((18, 14), "J5893 guide v03 (J5752 fix) - HOS 011 P5:15a (Lister carbolic spray, Victorian bench). Internal guide, not a film plate.", INK)
    g.text((18, 36), "v03: bottle nested behind the boiler's right flank on one base line; both feeds end INSIDE one nozzle body; cone lands inside the tray.", INK)
    g.callout((660, 150), TIP, f"ORIGIN: nozzle tip {TIP}, the only start of the spray")
    g.callout((660, 190), (500, 268), "steam pipe ends inside the nozzle body")
    g.callout((660, 230), (528, 340), "siphon tube rises from the bottle into the same nozzle body")
    g.callout((40, 700), (470, 560), "bottle tucked behind boiler flank (overlap x455-485), same base line")
    g.callout((700, 720), TARGET, f"cone lands on tray bed, inset 10% from both rims ({left_b[0]:.0f}-{right_b[0]:.0f}); clear air past right rim")
    g.text((18, H - 46), f"Cone edges {ang_l:.0f} and {ang_r:.0f} deg below horizontal (composition choice, not a measured historical spray angle).", BLUE, FONT_S)
    g.text((18, H - 26), "Boiler upright, wooden side handle, square cap; bottle against it (M0003436). Microscope far right; blank labels; no decade/city cue.", BLUE, FONT_S)
    return {"origin": TIP, "tray": TRAY, "cone_end_bounds": (left_b, right_b), "target": TARGET,
            "edge_deg": (round(ang_l, 1), round(ang_r, 1)), "boiler_bottle_overlap_x": (455, 485), "base_line_y": BASE}


ROWS = {"P4_08a": g_p4_08a, "P4_09a": g_p4_09a, "P5_07b": g_p5_07b, "P5_15a": g_p5_15a}

if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for row, fn in ROWS.items():
        for labelled, suffix in ((True, "guide_v03"), (False, "guide_clean_v03")):
            g = Guide(labelled)
            g.frame16x9()
            info = fn(g)
            g.im.save(out / f"{row}_{suffix}.png", optimize=True)
            if info and labelled:
                print(row, info)
