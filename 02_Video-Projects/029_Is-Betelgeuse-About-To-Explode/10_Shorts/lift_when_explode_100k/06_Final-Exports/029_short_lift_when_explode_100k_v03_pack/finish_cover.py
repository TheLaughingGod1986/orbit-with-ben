import subprocess, sys
sys.argv = ["x"]
import importlib.util
spec = importlib.util.spec_from_file_location("a", "/Users/benjaminoats/_desk/j4373/_assemble_029_when_explode_100k_v03.py")
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
OUT, STEM, REPO = a.OUT, a.STEM, a.REPO
(OUT / "stems").mkdir(exist_ok=True)
import shutil
for st in ("stem_vo.wav", "stem_sfx.wav", "stem_bed.wav"):
    shutil.copy2(a.WORK / st, OUT / "stems" / st)
cover = OUT / f"{STEM}_cover.jpg"
up = a.make_cover(cover); print("cover upscale", up)
assert up <= 2.0
cov = subprocess.run([sys.executable, str(REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py"), "short", str(cover),
    "--out", str(OUT / f"{STEM}_cover_preview.jpg"), "--score"], capture_output=True, text=True)
(OUT / f"{STEM}_cover_score.txt").write_text(cov.stdout + cov.stderr)
print("cover", cov.returncode, cov.stdout[-400:])
if cov.returncode: raise SystemExit(1)
