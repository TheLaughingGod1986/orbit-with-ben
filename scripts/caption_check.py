#!/usr/bin/env python3
"""Do a film's captions say what its script says, and spell its names the same way?

Captions are made by a speech reader, which hears the words but guesses the spelling. On 2 January 2027 a finished
film carried its pilot's name wrong 30 times on screen, beside picture labels that had it right.

FAIL when a name in the script comes out differently in the captions, or a number has another value.
LOOK at every other changed word: either the caption is wrong, or the voice said something else. Fix the caption, or
say which it was. Spelling, hyphens, and figures against number words ("ten", "10") are not reported.

    python3 scripts/caption_check.py <NARRATION.txt> <captions.srt>
"""
import difflib
import re
import sys
import unicodedata

UNITS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
    "eighteen nineteen".split())}
TENS = {w: 20 + 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split())}
ORDINAL = {"first": "one", "second": "two", "third": "three", "fifth": "five", "eighth": "eight", "ninth": "nine",
           "twelfth": "twelve"}
GLUE = {"a", "and", "the", "of", "o", "clock", "oclock", "percent", "mm", "millimetre", "millimeter", "millimetres",
        "millimeters", "mph", "miles", "per", "hour", "dollar", "dollars"}
SAME = {"sgt": "sergeant", "lt": "lieutenant", "capt": "captain", "cmdr": "commander", "dr": "doctor", "mr": "mister",
        "jr": "junior", "sr": "senior", "grey": "gray", "tyre": "tire", "axe": "ax", "towards": "toward", "aeroplane": "airplane"}
WORD = re.compile(r"[^\W_](?:[^\W_]|['.,:](?=[^\W_]))*")


def plain(text):
    text = unicodedata.normalize("NFKD", text.replace("\u2019", "'").replace("%", " percent "))
    text = "".join(c for c in text if not unicodedata.combining(c)).replace("-", " ").replace("$", " ")
    text = re.sub(r"\b([A-Z]{1,3})(\d)", r"\1 \2", text)
    return re.sub(r"(\d)([A-Z])\b", r"\1 \2", text)  # P-51B is said "P fifty-one B"


def key(word):
    w = re.sub(r"'s?$", "", word.lower())
    w = re.sub(r"[^a-z0-9]", "", w)
    w = SAME.get(w, w).replace("manoeuvre", "maneuver")
    w = re.sub(r"(arm|col|hon|lab|harb|fav|flav|vap|rum|neighb)our", r"\1or", w)
    w = re.sub(r"is(e|ed|es|ing)$", r"iz\1", w) if len(w) > 6 else w
    return re.sub(r"(met|lit|cent|theat|fib|calib)re(s?)$", r"\1er\2", w)


def number(word):
    """The value of one number word or figure, or None."""
    w = re.sub(r"[^a-z0-9:]", "", word.lower())
    if re.fullmatch(r"[\d:]+(st|nd|rd|th)?", w):
        return re.sub(r"\D", "", w)
    w = ORDINAL.get(w, w)
    if w.endswith("ieth"):
        w = w[:-4] + "y"
    elif w.endswith("th") and w[:-2] in UNITS or w in ("hundredth", "thousandth"):
        w = w[:-2]
    if w in UNITS:
        return UNITS[w]
    if w in TENS:
        return TENS[w]
    return {"hundred": "x100", "thousand": "x1000", "oh": 0}.get(w)


def values(words):
    """Every figure these words could be written as: 'nineteen forty four' is 1944, 'a hundred and five' is 105."""
    parts = [number(w) for w in words if key(w) not in GLUE]
    if not parts or None in parts:
        return None
    spoken, run = [], None
    for p in parts:
        if run is not None and isinstance(p, int) and 0 < p < 10 and run in TENS.values():
            spoken[-1] += p
            run = None
        else:
            spoken.append(p)
            run = p if isinstance(p, int) else None
    out = {"".join(str(p) for p in spoken if not str(p).startswith("x"))}
    total = group = 0
    for p in spoken:
        if p == "x100":
            group = (group or 1) * 100
        elif p == "x1000":
            total, group = total + (group or 1) * 1000, 0
        else:
            group += int(p or 0)
    out.add(str(total + group))
    return {v.lstrip("0") for v in out} | {v.lstrip("0") + "00" for v in out if len(v) <= 2}


def script_words(text):
    return WORD.findall(plain(text))


def caption_words(text):
    out = []
    for block in re.split(r"\n\s*\n", text.replace("\r", "").strip("\ufeff \n")):
        lines = block.strip().splitlines()
        at = next((i for i, line in enumerate(lines) if "-->" in line), None)
        if at is not None:
            when = re.sub(r"^0+:|,.*", "", lines[at].split("-->")[0].strip())
            out += [(w, when) for w in WORD.findall(plain(re.sub(r"<[^>]+>", "", " ".join(lines[at + 1:]))))]
    return out


def names(text):
    """Words the script writes with a capital in the middle of a sentence."""
    found = set()
    for sentence in re.split(r"[.!?:][\"')\u201d\u2019]*\s+|\n+|[\"\u201c]", plain(text)):
        found |= {key(w) for w in WORD.findall(sentence)[1:] if w[0].isupper() and len(w) > 1}
    return found - {key(w) for w in script_words(text) if w[0].islower()} - {"i", "im", "id", "ill", "ive"}


def pieces(words):
    """The words with each run of number words as one set of values, and the rest joined up."""
    out = []
    for w in words:
        figure = number(w) is not None or (key(w) in GLUE and out and isinstance(out[-1], list))
        if figure:
            if not (out and isinstance(out[-1], list)):
                out.append([])
            out[-1].append(w)
        elif out and isinstance(out[-1], str):
            out[-1] += key(w)
        else:
            out.append(key(w))
    return out


def same(said, shown):
    if "".join(map(key, said)) == "".join(map(key, shown)):
        return True
    a, b = pieces(said), pieces(shown)
    return len(a) == len(b) and all(
        type(x) is type(y) and (x == y if isinstance(x, str) else bool((values(x) or set()) & (values(y) or set())))
        for x, y in zip(a, b))


def compare(narration, srt):
    script, captions, known = script_words(narration), caption_words(srt), names(narration)
    fails, looks = [], []
    match = difflib.SequenceMatcher(None, [key(w) for w in script], [key(w) for w, _ in captions], autojunk=False)
    for op, i, j, k, l in match.get_opcodes():
        if op == "equal":
            continue
        said, shown = script[i:j], [w for w, _ in captions[k:l]]
        when = captions[min(k, len(captions) - 1)][1] if captions else "0:00"
        a, b = values(said), values(shown)
        if same(said, shown) or (a and b and a & b):
            continue
        line = f"{when}  script: {' '.join(said) or '(nothing)'}  |  caption: {' '.join(shown) or '(nothing)'}"
        if op == "delete" and len(said) > 3:
            looks.append(f"{when}  not in the captions ({len(said)} words): {' '.join(said[:12])} ...")
        elif a and b or shown and any(key(w) in known for w in said):
            fails.append(line)
        else:
            looks.append(line)
    return fails, looks


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    fails, looks = compare(*(open(p, encoding="utf-8-sig").read() for p in argv))
    for line in fails:
        print("FAIL", line)
    for line in looks:
        print("LOOK", line)
    print(f"{'FAIL' if fails else 'PASS'}: {len(fails)} names or numbers wrong, {len(looks)} other words to look at")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
