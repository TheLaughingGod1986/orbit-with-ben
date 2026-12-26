# J7103: independent packaging marks for WW2 028, 026, 024 and 025

Marked by Gemini on the MacBook (`macbook`), 26 Dec 2026, GBP 0. Nothing was changed in YouTube Studio, on the NAS, or in `05_Analytics/scorecard/film_scores.json`.

**Independence check.** Claude Code built all four chosen thumbnails (`J7040`, `J7041`, `J7057`, `J7075`/`J7082`). No Claude session marked this job; Gemini on the MacBook inspected the files independently. This is a worker mark, not a final OK or Chief lock.

**How they were checked.** Every chosen file was read directly from the NAS, verified by SHA-256 against its `THUMBS_J70*_v01.json` manifest (all four matched), and visually inspected both at full size (`1280 x 720`) and at true phone size (`168 x 94`), alongside each film's `phone_sheet_168.png` and existing alternative options (`B` full size where checked for comparison) and the opening 30 seconds of each film's current `01_Script/SCRIPT.md`.

| Film | Chosen file (NAS `08_Thumbs/`) | Verified SHA-256 | Dimensions checked |
|---|---|---|---|
| WW2:028 | `028_B-17-Ball-Turret-Gunner/08_Thumbs/J7040_v01/028_J7040_A_v01.png` | `6b0fe7aeab692257da3b414f74750249fae73602d9f7580f66867a67952ff02f` | `1280 x 720` and `168 x 94` (`_A_168.png`) |
| WW2:026 | `026_Akutan-Zero-Captured-Fighter/08_Thumbs/J7041_v01/026_J7041_A_v01.png` | `905a2b73f9914868e89b7b5cc0de7ab2f5f69155032ade195d80ffcb9ed0e7e4` | `1280 x 720` and `168 x 94` (`_A_168.png`) |
| WW2:024 | `024_P-39-Airacobra-Engine-Behind-The-Pilot/08_Thumbs/J7057_v01/024_J7057_A_v01.png` | `4dd54a92f99838d6109a4a642ce98287b964fc54886fd64ec87a2101d0d74950` | `1280 x 720` and `168 x 94` (`_A_168.png`) |
| WW2:025 | `025_Hawker-Typhoon-Tail-Failures/08_Thumbs/J7075_v01/025_J7075_A_v02.png` | `e992ba0919bd5b96843a28f76dedc74e3561cb5e2f29f2d884df2427323af43f` | `1280 x 720` and `168 x 94` (`_A_v02_168.png`) |

## Summary

| Film | Title | `titlePlain` | `titleHook` | Title | `thumbReads` | `thumbSameStory` | Thumb | Packaging | Fix needed? |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| WW2:028 | The Gun Turret Built to Hang Under a Bomber | yes | **no** | **1/2** | yes | yes | **2/2** | **3/4** | **Yes** — swap title to existing Option B (`The Turret Built to Fold a Gunner Into a Ball`, 45 chars, GBP 0) |
| WW2:026 | The Zero Built Without Armor, Found Upside Down | yes | yes | **2/2** | yes | yes | **2/2** | **4/4** | No |
| WW2:024 | The Fighter Built Around a 37mm Cannon | yes | yes | **2/2** | yes | yes | **2/2** | **4/4** | No |
| WW2:025 | His Hawker Typhoon Lost Its Tail at 27,000 Feet | yes | yes | **2/2** | yes | yes | **2/2** | **4/4** | No |

Per `05_Analytics/scorecard/README.md`, a lost title or thumbnail point is fixed, not waived. Three of the four packages earn **4 of 4** (`026`, `024`, `025`); **`028` earns 3 of 4** because its title loses the hook point while its thumbnail earns both points.

---

## WW2:028 — "The Gun Turret Built to Hang Under a Bomber": `MAN INSIDE` (Option A), 3 of 4

### Title (1 of 2)

| Point | Mark | Why |
|---|---|---|
| Says plainly what the film is about (`titlePlain`) | **yes** | Names the subject plainly (an underbelly gun turret on a bomber), fitting the J6211 trial formula with "B-17 ball turret" in sentence 1 of the description and matching `SCRIPT.md` v04 inside 0:30. |
| Carries a hook (`titleHook`) | **no** | Has no question, no number, no person and no real turn: "built to hang under a bomber" merely describes the mounting position of a belly turret (many bomber belly turrets were remote-controlled) and leaves the whole human hook (`MAN INSIDE`) out of the title. |

### Thumbnail (2 of 2)

| Point | Mark | Why |
|---|---|---|
| Reads at phone size (`thumbReads`) | **yes** | At `168 x 94`, the four-engine WW2 bomber flying past a flak burst has a sharp, unmistakable full-aircraft silhouette, and the small dark sphere hanging beneath the belly stands out cleanly against the pale lower sky right at the tip of the yellow arrow, with `MAN INSIDE` crisp and legible. |
| Same story as the title (`thumbSameStory`) | **yes** | Shows a bomber in flight, points directly at the hanging underbelly turret, and adds the human hook `MAN INSIDE` without repeating the title's words; matches `SCRIPT.md` v04's opening scene. |

**Notes on alternatives.** The ball itself is small at `168 x 94`, but Option A still beats the other existing images: Option B (*Memphis Belle*, `CURLED INSIDE`) keeps the ball the same size against dark trees/ground where it has weaker contrast, and Option C (`NO CHUTE`) shows a waist gun rather than a ball turret.

**Single cheapest fix (for `titleHook: no`).** Keep Option A's thumbnail (`028_J7040_A_v01.png`, `MAN INSIDE`) and swap the title to **existing Option B from `THUMBS_TITLES_J7040.md`**: **`The Turret Built to Fold a Gunner Into a Ball`** (45 chars, GBP 0, text-only change). It stays inside the J6211 `"The [machine] Built to [act]"` formula, adds both a person (`a Gunner`) and a vivid physical hook (`Fold ... Into a Ball`), is already delivered inside 0:30 of `SCRIPT.md` v04 (v04 para 2: Magee curled knees-up inside the hanging ball), and pairs tightly with `MAN INSIDE` on Option A (giving 4 of 4 packaging).

---

## WW2:026 — "The Zero Built Without Armor, Found Upside Down": `UPSIDE DOWN` (Option A), 4 of 4

### Title (2 of 2)

| Point | Mark | Why |
|---|---|---|
| Says plainly what the film is about (`titlePlain`) | **yes** | Names the exact fighter (`The Zero`), its defining design trade-off (`Built Without Armor`), and the discovery that opens the film (`Found Upside Down`), delivered inside the first minute of `SCRIPT.md` v04. |
| Carries a hook (`titleHook`) | **yes** | Pairs two sharp turns — a fighter built with no armor at all and found upside down — raising immediate curiosity about how it ended up on its back and what its capture revealed without giving away the flight-test answer. |

### Thumbnail (2 of 2)

| Point | Mark | Why |
|---|---|---|
| Reads at phone size (`thumbReads`) | **yes** | Unlike Yamato's cut-off top-down deck, the whole aircraft from nose to tail sits inside the frame at `168 x 94`: bright white propeller blades on the left, a long white wing sweeping diagonally across dark marsh grass, the horizontal fuselage and tailplane on the right, and legible `UPSIDE DOWN` text—a stranger reads a crashed propeller plane on its back in grass immediately. |
| Same story as the title (`thumbSameStory`) | **yes** | The title ends on `Found Upside Down`, `SCRIPT.md` v04 opens on the 10 July 1942 sighting with NH 82481 on frame 0, and Option A shows that exact aircraft lying upside down in the Akutan marsh with `UPSIDE DOWN`. |

No fix needed. Minor visual note (not a point deduction): `026_J7041_A_v01.png` carries a narrow white vertical scan margin along the bottom-right edge of the photo just above the black band at `1280 x 720`; it is barely visible at `168 x 94` and does not warrant a rebuild unless the thumbnail is ever re-exported.

---

## WW2:024 — "The Fighter Built Around a 37mm Cannon": `37MM CANNON` (Option A), 4 of 4

### Title (2 of 2)

| Point | Mark | Why |
|---|---|---|
| Says plainly what the film is about (`titlePlain`) | **yes** | States plainly that the film is about a fighter aircraft designed around a 37mm cannon (`P-39 Airacobra` goes in description sentence 1 under the J6211 trial rule, matching `WW2:019`), delivered at 0:12 in `SCRIPT.md` v05. |
| Carries a hook (`titleHook`) | **yes** | Carries both a hard non-year number (`37mm`) and a striking engineering premise—building an entire fighter around one giant cannon. |

### Thumbnail (2 of 2)

| Point | Mark | Why |
|---|---|---|
| Reads at phone size (`thumbReads`) | **yes** | Strongest phone-size read of the four: at `168 x 94` the close-up fighter nose, spinning propeller blur, cockpit, wing and leaning crewman fill the frame against bright winter sky, and the thick cannon barrel protruding from the spinner is clearly visible right under the yellow arrow tip beside crisp `37MM CANNON` text. |
| Same story as the title (`thumbSameStory`) | **yes** | Points directly at the 37mm cannon barrel firing through the propeller hub on a fighter's nose, delivering the exact promise of `"The Fighter Built Around a 37mm Cannon"` and the 0:12 opening beat. |

No fix needed.

---

## WW2:025 — "His Hawker Typhoon Lost Its Tail at 27,000 Feet": `HE LIVED` (Option A v02), 4 of 4

### Title (2 of 2)

| Point | Mark | Why |
|---|---|---|
| Says plainly what the film is about (`titlePlain`) | **yes** | Names the exact aircraft in full (`Hawker Typhoon`), the pilot (`His`), and the opening crisis (`Lost Its Tail at 27,000 Feet`), delivered by 0:15 in `SCRIPT.md` v03. |
| Carries a hook (`titleHook`) | **yes** | Combines a person (`His`), a hard non-year number (`27,000 Feet`), and an immediate high-stakes disaster (`Lost Its Tail`). |

### Thumbnail (2 of 2)

| Point | Mark | Why |
|---|---|---|
| Reads at phone size (`thumbReads`) | **yes** | At `168 x 94`, the banking WW2 fighter high above bright clouds reads immediately—nose and spinning prop on the left, bold black-and-white striped wing with wing cannon across the middle, tail fin and tailplane on the right, yellow arrow pointing cleanly up at the tail against bright cloud, and left-aligned `HE LIVED` crisp and clear of YouTube's bottom-right duration badge. |
| Same story as the title (`thumbSameStory`) | **yes** | The banking Typhoon above clouds matches `27,000 Feet`, the arrow on the tail matches `Lost Its Tail`, and `HE LIVED` adds the human turn delivered at 0:28 in `SCRIPT.md` v03 without repeating a word of the title or giving away the engineering answer held until 74%. |

No fix needed. Minor visual note (not a point deduction): at `1280 x 720`, the arrow tip sits slightly aft of the riveted transport-joint seam (pointing toward the dark tailwheel cutout just behind the white fuselage band); at `168 x 94` it reads cleanly as pointing at the base of the tail, so no rebuild is required.
