"""J6153: run the v05 builder's prepare-enrollment (which calls terminal_loop.validate -> source_preflight)
against the canonical NAS R02 file, capture the validate() result verbatim, and check the R02 row source."""
import importlib.util, json, subprocess, sys, hashlib
from pathlib import Path
wt, film, out, dest = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
builder = next(wt.glob("02_Video-Projects/034_*/10_Shorts/short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v03.py"))
sys.path.insert(0, str(wt / "scripts")); sys.path.insert(0, str(builder.parent))
spec = importlib.util.spec_from_file_location("b", builder); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
canon = film / b.R02_OBS_FINAL_REL
b.configure_v05_preparation(canon)
captured = []
orig = b.loop.validate
def wrap(*a, **k):
    r = orig(*a, **k); captured.append(r); return r
b.loop.validate = wrap
res = b.run_prepare_enrollment(film.resolve(strict=True), out)
cuts = json.loads((out / "cuts_v05_enrollment.json").read_text())
r02 = next(c for c in cuts if c["row"] == "R02")
src = Path(r02["source"])
probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
    "stream=codec_name,width,height,avg_frame_rate,nb_read_frames,sample_aspect_ratio,color_space,color_transfer,color_primaries", "-of", "json", str(src)]))["streams"][0]
def frame_sha(n):
    vf = f"select='eq(n\\,{n})',scale=3413:1920:flags=lanczos,crop=1080:1920:1600:0,setsar=1/1"
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(src), "-vf", vf, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return dict(frame=n, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
f0, f66 = r02["framing"]["source_frames"]
record = dict(job="J6153", builder=str(builder.relative_to(wt)), builder_sha256=b.loop.digest(builder),
    canonical_digests=res["canonical_digests"],
    source_preflight_validate_calls=captured,
    r02_row=dict(source=str(src), source_equals_canonical=(src == canon.resolve()), exists=src.is_file(),
        bytes=src.stat().st_size, sha256=b.loop.digest(src), expected_sha256=b.R02_OBS_SHA,
        sha_match=b.loop.digest(src) == b.R02_OBS_SHA, probe=probe, declared_source_frames=[f0, f66],
        within_bounds=int(probe["nb_read_frames"]) > f66, decoded_endpoints=[frame_sha(f0), frame_sha(f66)]))
dest.write_text(json.dumps(record, indent=2, default=str) + "\n")
print(json.dumps(dict(statuses=[(c.get("status"), c.get("eligible_cut"), c.get("errors")) for c in captured], r02_sha_match=record["r02_row"]["sha_match"], within=record["r02_row"]["within_bounds"]), default=str))
