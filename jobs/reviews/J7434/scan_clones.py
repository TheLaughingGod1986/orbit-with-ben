"""List studio git clones (a .git directory) on the Mini and report hook state. Counts only; no paths printed unless --paths."""
import hashlib, json, os, pathlib, subprocess, sys
STUDIO = ("orbit-with-ben", "history-of-science", "ww2-channel", "studio")
ROOTS = [pathlib.Path.home() / "YouTube", pathlib.Path.home() / "_desk", pathlib.Path("/Volumes/MiniWork"),
         pathlib.Path.home() / "Projects", pathlib.Path.home()]
canon = hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()
seen, rows = set(), []
for root in ROOTS:
    if not root.exists():
        continue
    depth0 = len(root.parts)
    maxd = 1 if root == pathlib.Path.home() else 6
    for dp, dns, fns in os.walk(root):
        d = pathlib.Path(dp)
        if len(d.parts) - depth0 >= maxd or d.name in ("node_modules", ".Trash", "Library", "_archive") or d.name.startswith("._"):
            dns[:] = []
            continue
        if ".git" in dns or ".git" in fns:
            g = d / ".git"
            if g.is_dir() and d.resolve() not in seen:
                seen.add(d.resolve())
                url = subprocess.run(["git", "-C", str(d), "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
                name = url.rstrip("/").split("/")[-1].removesuffix(".git") if "github.com" in url else ""
                if name in STUDIO:
                    hooks = subprocess.run(["git", "-C", str(d), "rev-parse", "--git-path", "hooks"], capture_output=True, text=True).stdout.strip()
                    hp = pathlib.Path(hooks) if os.path.isabs(hooks) else d / hooks
                    gp = hp / "studio_git_identity.py"
                    # cursor dispatcher: guard lives at the original path
                    pf = hp / ".cursor-original-hooks-path"
                    if pf.is_file():
                        t = pathlib.Path(pf.read_text().rstrip("\n")); t = t if t.is_absolute() else d / t
                        gp = t / "studio_git_identity.py"
                    h = hashlib.sha256(gp.read_bytes()).hexdigest() if gp.is_file() else "none"
                    rows.append({"path": str(d), "repo": name, "guard": h[:12], "current": h == canon})
            dns[:] = [x for x in dns if x != ".git"]
summary = {"clones": len(rows), "by_repo": {}, "guard_current": sum(r["current"] for r in rows)}
for r in rows:
    summary["by_repo"][r["repo"]] = summary["by_repo"].get(r["repo"], 0) + 1
hashes = {}
for r in rows: hashes[r["guard"]] = hashes.get(r["guard"], 0) + 1
summary["guard_hashes"] = hashes
print(json.dumps(summary))
if "--paths" in sys.argv:
    pathlib.Path(sys.argv[sys.argv.index("--paths") + 1]).write_text("\n".join(r["path"] for r in rows) + "\n")
