"""J7208: made-up-folder test for archive_miniwork_scratch.py. Touches only a temp dir (no NAS, no real archive).

Run: python3 scripts/test_archive_miniwork_scratch.py
"""
import importlib.util
import json
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def load(argv):
    sys.argv = ["archive_miniwork_scratch.py", *argv]
    spec = importlib.util.spec_from_file_location("ams_under_test", os.path.join(HERE, "archive_miniwork_scratch.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def make(path, files, old=True):
    for rel, data in files.items():
        p = os.path.join(path, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(data)
    if old:
        t = time.time() - 10 * 86400
        for dp, dns, fns in os.walk(path, topdown=False):
            for n in fns + dns:
                os.utime(os.path.join(dp, n), (t, t), follow_symlinks=False)
        os.utime(path, (t, t))


def age(p):
    t = time.time() - 10 * 86400
    os.utime(p, (t, t), follow_symlinks=False)


def main():
    fails = []
    with tempfile.TemporaryDirectory() as tmp:
        src, root = os.path.join(tmp, "src"), os.path.join(tmp, "nas")
        os.makedirs(src)
        os.makedirs(root)
        queue = os.path.join(tmp, "queue.json")
        json.dump({"jobs": [
            {"id": "J9001", "status": "open", "body": "work in Volumes/MiniWork/scratch/keepme_by_path"},
            {"id": "J9002", "status": "blocked", "body": ""},
            {"id": "J9003", "status": "done", "body": "good_folder"},
        ]}, open(queue, "w"))
        make(os.path.join(src, "good_folder"), {"a.txt": b"alpha", "sub/b.bin": os.urandom(300000), "sub/deep/c": b""})
        os.symlink("a.txt", os.path.join(src, "good_folder", "link"))
        age(os.path.join(src, "good_folder", "link"))
        age(os.path.join(src, "good_folder"))
        make(os.path.join(src, "damaged_folder"), {"x.txt": b"x" * 5000, "y.txt": b"y" * 5000})
        make(os.path.join(src, "has_master"), {"023_v05_MASTER.mp4": b"not really video"})
        make(os.path.join(src, "J9002cc"), {"n.txt": b"n"})
        make(os.path.join(src, "keepme_by_path"), {"n.txt": b"n"})
        make(os.path.join(src, "fresh_folder"), {"n.txt": b"n"}, old=False)
        with open(os.path.join(src, "loose.log"), "w") as f:
            f.write("loose")
        age(os.path.join(src, "loose.log"))

        m = load(["3", "--src", src, "--root", root, "--queue", queue, "--log", os.path.join(tmp, "log")])
        real_run = m.subprocess.run

        def run(cmd, *a, **k):
            r = real_run(cmd, *a, **k)
            # damage the tar of damaged_folder after tar exits 0: flip bytes inside y.txt's data
            if cmd[:2] == ["/usr/bin/tar", "-cf"] and cmd[1:] and cmd[2].endswith("damaged_folder.tar"):
                with open(cmd[2], "r+b") as f:
                    data = f.read()
                    i = data.find(b"y" * 100)
                    f.seek(i)
                    f.write(b"Z" * 100)
            return r

        m.subprocess.run = run
        rc = m.main()
        dest = os.path.join(root, "test-src", m.TODAY)
        out = sorted(os.listdir(dest))
        print("NAS dest:", out)

        def check(cond, what):
            print(("ok   " if cond else "FAIL ") + what)
            if not cond:
                fails.append(what)

        check(rc == 0, "main returns 0")
        check(not os.path.exists(os.path.join(src, "good_folder")), "good folder removed after full hash match")
        check("good_folder.tar" in out and "good_folder.tar.sha256" in out, "good tar + sha256 manifest written")
        check(len(open(os.path.join(dest, "good_folder.tar.sha256")).read().splitlines()) == 3, "manifest lists 3 files")
        check(os.path.isdir(os.path.join(src, "damaged_folder")), "damaged tar: folder kept")
        check(any(n.startswith("damaged_folder.tar.FAILED-") for n in out) and "damaged_folder.tar" not in out,
              "damaged tar set aside, not deleted, not left as a good copy")
        logtxt = open(os.path.join(tmp, "log")).read()
        check("FAILED (folder kept): damaged_folder.tar: differs damaged_folder/y.txt" in logtxt, "mismatch logged")
        check(os.path.isdir(os.path.join(src, "has_master")) and "has_master.tar" not in out, "film master folder untouched")
        check(os.path.isdir(os.path.join(src, "J9002cc")), "blocked job's folder untouched")
        check(os.path.isdir(os.path.join(src, "keepme_by_path")), "folder named in an open job untouched")
        check(os.path.isdir(os.path.join(src, "fresh_folder")), "recent folder skipped")
        check(not os.path.exists(os.path.join(src, "loose.log")) and any(n.startswith("_loose-files-") and n.endswith(".tar") for n in out),
              "loose file archived after hash match")

        # second pass: a truncated (unreadable) tar
        make(os.path.join(src, "trunc_folder"), {"big.bin": os.urandom(200000)})

        def run2(cmd, *a, **k):
            r = real_run(cmd, *a, **k)
            if cmd[:2] == ["/usr/bin/tar", "-cf"] and cmd[2].endswith("trunc_folder.tar"):
                os.truncate(cmd[2], 4096)
            return r

        m.subprocess.run = run2
        m.main()
        out = sorted(os.listdir(dest))
        check(os.path.isdir(os.path.join(src, "trunc_folder")), "truncated tar: folder kept")
        check(any(n.startswith("trunc_folder.tar.FAILED-") for n in out), "truncated tar set aside")

        # unreadable queue -> archive nothing
        make(os.path.join(src, "q_folder"), {"a": b"a"})
        m2 = load(["3", "--src", src, "--root", root, "--queue", os.path.join(tmp, "nope.json"), "--log", os.path.join(tmp, "log")])
        check(m2.main() == 1 and os.path.isdir(os.path.join(src, "q_folder")), "unreadable job queue: nothing archived")
    print("PASS" if not fails else f"FAIL {len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
