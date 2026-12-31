"""jobs.py: any able agent claims the oldest job it can do; stalled claims are taken over; the board follows."""
import datetime as dt, json, os, pathlib, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from unittest.mock import patch
import jobs  # noqa: E402
import studio  # noqa: E402

T0 = dt.datetime(2026, 10, 7, 12, 0, tzinfo=dt.timezone.utc)
MIN = dt.timedelta(minutes=1)


_OWN_WORLD = []


def setUpModule():
    """These tests state the queue's rules, not the state of the machine they run on. On 11 Nov 2026 two of them failed
    on the Mini and passed everywhere else: its film store was mounted and held film 032, so a harvest job read as
    reachable from the MacBook; and its live board gave film 025 an air date, which ranks a film's job ahead of an
    urgent one (Ben, 8 Nov: oldest film first). So nothing here reads the live board, the film store, the relay's
    state folder or the MacBook's browser list. A test that needs one of them sets it itself."""
    tmp = tempfile.TemporaryDirectory()
    _OWN_WORLD.append(tmp)
    nowhere = pathlib.Path(tmp.name)
    for p in (patch("workflow_board.load_tracker", return_value={}),
              patch.object(jobs, "STUDIO_LIVE_ROOT", nowhere / "no-film-store"),
              patch.object(jobs.chief_relay, "STATE", nowhere / "no-state"),
              mock.patch.dict(os.environ, {"MACBOOK_CDP": ""})):
        p.start()
        _OWN_WORLD.append(p)


def tearDownModule():
    for p in reversed(_OWN_WORLD[1:]):
        p.stop()
    _OWN_WORLD[0].cleanup()
    _OWN_WORLD.clear()


def queue(*specs):
    d = {"next_id": 1, "jobs": []}
    for needs, title, kw in specs:
        jobs.do_add(d, title=title, needs=needs, body="", by="claude", at=T0, **kw)
    return d


class Next(unittest.TestCase):
    def test_claim_starts_with_zero_progress_and_preserves_resume(self):
        d = queue(("mini", "cut", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        self.assertEqual((j["progress"]["step"], j["progress"]["of"]), (0, 3))
        self.assertTrue(j["progress"]["default_plan"])
        jobs.do_progress(j, "cursor", 1, 5, T0 + MIN, "Brief checked")
        jobs.do_next(d, "cursor", {"mini"}, T0 + 2 * MIN)
        self.assertEqual((j["progress"]["step"], j["progress"]["of"]), (1, 5))
        self.assertNotIn("default_plan", j["progress"])

    def test_legacy_claim_gets_baseline_when_resumed(self):
        d = queue(("mini", "cut", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        del j["progress"]
        jobs.do_next(d, "cursor", {"mini"}, T0 + MIN)
        self.assertEqual(j["progress"]["step"], 0)

    def test_a_claim_it_cannot_resume_is_handed_back_and_it_takes_other_work(self):
        # 5 Nov 2026: Gemini held J1100 (waiting for verified audio_input) and sat idle for an hour.
        d = queue(("mini", "listen", {}), ("mini", "write", {}))
        held = jobs.do_next(d, "gemini", {"mini"}, T0)
        held["required_capabilities"] = ["audio_input"]
        with patch.object(jobs.chief_relay, "worker_capabilities", return_value={}):
            j = jobs.do_next(d, "gemini", {"mini"}, T0 + MIN)
        self.assertEqual(j["title"], "write")
        self.assertEqual((held["status"], held["by"]), ("open", ""))
        self.assertIn("progress kept", held["history"][-1]["what"])

    def test_takes_the_oldest_job_it_can_do(self):
        d = queue(("cloud", "review", {}), ("mini", "cut", {}), ("mini", "thumbs", {}))
        j = jobs.do_next(d, "cursor", {"mini", "any"}, T0)
        self.assertEqual((j["id"], j["status"], j["by"]), ("J0002", "claimed", "cursor"))
        self.assertEqual(j["eta"], "2026-10-07T14:00Z")  # default 120 min

    def test_whoever_is_up_gets_the_job_not_whoever_was_meant_to(self):
        d = queue(("mini", "cut", {}))
        self.assertIsNone(jobs.do_next(d, "claude", {"cloud", "any"}, T0))  # Claude can't do Mini work
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0)["by"], "cursor")  # Grok is down; Cursor takes it

    def test_a_live_claim_is_not_taken_but_a_stalled_one_is(self):
        d = queue(("mini", "cut", {"eta_min": 30}))
        jobs.do_next(d, "chief", {"mini"}, T0)
        self.assertIsNone(jobs.do_next(d, "cursor", {"mini"}, T0 + 10 * MIN))
        j = jobs.do_next(d, "cursor", {"mini"}, T0 + 76 * MIN)
        self.assertEqual(j["by"], "cursor")
        self.assertIn("took over a stalled claim by chief", j["history"][-1]["what"])

    def test_quick_jobs_go_before_a_long_released_one(self):
        d = queue(("mini", "first cut", {"eta_min": 720}), ("mini", "pickup", {"eta_min": 30}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        self.assertEqual(j["title"], "pickup")
        jobs.do_done(j, "cursor", "ok", T0)
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0)["title"], "first cut")

    def test_the_focus_films_jobs_go_first(self):
        d = queue(("mini", "disk move", {"eta_min": 30}), ("mini", "025 rough v02", {"film": "025", "stage": "edit", "eta_min": 240}),
                  ("mini", "022 covers", {"film": "022", "stage": "thumbs", "eta_min": 30}))
        d["focus"] = ["025"]
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0)["title"], "025 rough v02")  # long, but the focus film
        self.assertLess(jobs.order({"id": "J8", "film": "025"}, ["025"]), jobs.order({"id": "J9", "film": "022"}, ["025"]))
        jobs.do_done(d["jobs"][1], "cursor", "ok", T0)
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0)["title"], "022 covers")  # a film's job before admin

    def test_a_job_for_one_agent_is_only_that_agents(self):
        d = queue(("any", "ideas from Codex", {}), ("mini", "cut", {}))
        jobs.find(d, "J0001")["for"] = "codex"
        self.assertEqual(jobs.do_next(d, "cursor", {"mini", "any"}, T0)["id"], "J0002")
        jobs.find(d, "J0002")["status"] = "open"; jobs.find(d, "J0002")["by"] = ""
        jobs.find(d, "J0002")["urgent"] = True
        self.assertEqual(jobs.do_next(d, "codex", {"mini", "any"}, T0)["id"], "J0002")  # named ownership no longer jumps urgency

    def test_urgent_jobs_run_in_the_order_named(self):
        d = queue(*[("mini", f"j{i}", {"film": "026", "stage": "edit"} if i == 2 else {}) for i in range(1, 6)])
        d["focus"] = ["026"]
        jobs.find(d, "J0004")["urgent"] = True  # an older plain true stays ahead of newly named ones
        self.assertEqual(jobs.do_urgent(d, [jobs.find(d, "J0003"), jobs.find(d, "J0001")]), ["J0004", "J0003", "J0001"])
        self.assertEqual(jobs.do_urgent(d, [jobs.find(d, "J0004")]), ["J0003", "J0001", "J0004"])  # re-named: moves back
        got = []
        for _ in range(5):
            j = jobs.do_next(d, "cursor", {"mini"}, T0)
            got.append(j["id"])
            jobs.do_done(j, "cursor", "ok", T0)
        self.assertEqual(got, ["J0003", "J0001", "J0004", "J0002", "J0005"])  # urgent by rank, then the focus film
        self.assertEqual(jobs.do_urgent(d, [jobs.find(d, "J0001")], off=True), [])  # all done: none live

    def test_an_urgent_job_goes_ahead_of_the_focus_film(self):
        d = queue(("mini", "025 rough v02", {"film": "025", "stage": "edit", "eta_min": 240}), ("mini", "disk move", {"eta_min": 240}))
        d["focus"] = ["025"]
        jobs.find(d, "J0002")["urgent"] = True
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0)["title"], "disk move")

    def test_watch_flags_a_quiet_mini_and_what_waits_on_ben(self):
        d = queue(("mini", "cut", {}), ("ben", "sign in", {}))
        self.assertTrue(jobs.do_watch(d, T0 + 4 * 60 * MIN)["quiet"])  # Mini work waiting, nobody touched it for 4 h
        self.assertEqual([b["id"] for b in jobs.do_watch(d, T0)["ben"]], ["J0002"])
        j = jobs.do_next(d, "cursor", {"mini"}, T0 + 4 * 60 * MIN)
        self.assertFalse(jobs.do_watch(d, T0 + 5 * 60 * MIN)["quiet"])  # a live claim: someone is on it
        jobs.do_release(j, "cursor", "stopping point", T0 + 5 * 60 * MIN)
        self.assertFalse(jobs.do_watch(d, T0 + 6 * 60 * MIN)["quiet"])  # touched an hour ago
        self.assertTrue(jobs.do_watch(d, T0 + 9 * 60 * MIN)["quiet"])

    def test_finish_what_you_hold_first(self):
        d = queue(("mini", "a", {}), ("mini", "b", {}))
        jobs.do_next(d, "cursor", {"mini"}, T0)
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0 + MIN)["id"], "J0001")

    def test_after_waits_for_the_other_job(self):
        d = queue(("mini", "cut", {}), ("cloud", "review the cut", {"after": "J0001"}))
        self.assertIsNone(jobs.do_next(d, "claude", {"cloud"}, T0))
        jobs.do_next(d, "cursor", {"mini"}, T0)
        jobs.do_done(jobs.find(d, "J0001"), "cursor", "cut up", T0 + MIN)
        self.assertEqual(jobs.do_next(d, "claude", {"cloud"}, T0 + 2 * MIN)["id"], "J0002")


class Lifecycle(unittest.TestCase):
    def test_only_the_holder_can_finish_and_release_reopens(self):
        d = queue(("mini", "cut", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        with self.assertRaises(ValueError):
            jobs.do_done(j, "chief", "x", T0)
        jobs.do_release(j, "cursor", "stopping point", T0 + MIN)
        self.assertEqual((j["status"], j["by"]), ("open", ""))
        self.assertEqual(jobs.do_next(d, "chief", {"mini"}, T0 + 2 * MIN)["by"], "chief")

    def test_blocked_jobs_wait_for_reopen(self):
        d = queue(("mini", "cut", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        jobs.do_block(j, "cursor", "needs Ben: credit", T0)
        self.assertIsNone(jobs.do_next(d, "chief", {"mini"}, T0 + MIN))
        with patch.object(jobs.chief_relay,"is_elected_chief",return_value=True):
            jobs.do_reopen(j, "claude", "credit topped by Ben", T0 + 2 * MIN)
        self.assertEqual(jobs.do_next(d, "chief", {"mini"}, T0 + 3 * MIN)["id"], "J0001")

    def test_bad_input_is_refused(self):
        d = queue()
        with self.assertRaises(ValueError):
            jobs.do_add(d, title="x", needs="robot", body="", by="claude", at=T0)
        with self.assertRaises(ValueError):
            jobs.do_add(d, title="x", needs="mini", body="", by="claude", at=T0, film="022")

    def test_render_shows_stalled_and_live_jobs_only(self):
        d = queue(("mini", "cut", {"eta_min": 10}), ("cloud", "old", {}))
        jobs.do_next(d, "cursor", {"mini"}, T0)
        jobs.do_cancel(jobs.find(d, "J0002"), "claude", "", T0)
        md = jobs.render(d, T0 + 56 * MIN)
        self.assertIn("| J0001 | mini | **stalled** | cursor |", md)
        self.assertNotIn("| J0002 |", md)


class Stuck(unittest.TestCase):
    """The relay parks a job whose runs keep hitting the time cap on one step (10 Nov 2026, J2466)."""

    def test_it_goes_to_the_chief_and_keeps_its_progress(self):
        j = {"id": "J0400", "status": "claimed", "by": "codex", "since": "2026-10-07T11:00Z", "eta": "2026-10-07T13:00Z",
             "progress": {"step": 2, "of": 5}, "history": []}
        jobs.do_stuck(j, "relay", 3, T0)
        self.assertEqual((j["status"], j["eta"]), ("blocked", ""))
        self.assertTrue(j["result"].startswith("parked for Chief: 3 runs in a row hit the time cap at step 2 of 5"))
        self.assertEqual(j["progress"], {"step": 2, "of": 5})
        self.assertTrue(j["history"][-1]["what"].startswith("blocked: parked for Chief"))
        self.assertEqual(j["history"][-1]["by"], "relay")

    def test_a_job_with_no_steps_yet_says_its_first_step(self):
        j = {"id": "J0401", "status": "open", "history": []}
        jobs.do_stuck(j, "relay", 4, T0)
        self.assertIn("4 runs in a row hit the time cap at its first step", j["result"])

    def test_a_finished_job_is_left_alone(self):
        with self.assertRaises(ValueError):
            jobs.do_stuck({"id": "J0402", "status": "done", "history": []}, "relay", 3, T0)

    def test_cli_stuck(self):
        d = queue(("mini", "clean up old branches", {}))
        jobs.do_next(d, "cursor", {"mini"}, T0)
        saved = []
        with tempfile.TemporaryDirectory() as tmp:
            old = (jobs.load, jobs.save, jobs.QUEUE, jobs.JOBS_MD, jobs.publish_board, jobs.heartbeat)
            jobs.load, jobs.save = (lambda *a: d), (lambda data, *a: saved.append(data))
            jobs.QUEUE = pathlib.Path(tmp) / "queue.json"   # the real archive must not decide a test job's fate
            jobs.JOBS_MD, jobs.publish_board, jobs.heartbeat = pathlib.Path(tmp) / "JOBS.md", (lambda: None), (lambda a: None)
            try:
                rc = jobs.main(["stuck", "J0001", "--agent", "relay", "--runs", "3"])
            finally:
                jobs.load, jobs.save, jobs.QUEUE, jobs.JOBS_MD, jobs.publish_board, jobs.heartbeat = old
        self.assertEqual(rc, 0)
        self.assertEqual(saved[0]["jobs"][0]["status"], "blocked")
        self.assertIn("parked for Chief: 3 runs in a row", saved[0]["jobs"][0]["result"])


class BoardLink(unittest.TestCase):
    def test_a_film_job_claims_and_releases_its_board_stage(self):
        with tempfile.TemporaryDirectory() as tmp:
            films = pathlib.Path(tmp)
            (films / "022_Sun").mkdir()
            old = studio.FILMS
            studio.FILMS = films
            try:
                d = queue(("mini", "first cut", {"film": "022", "stage": "edit"}))
                j = jobs.do_next(d, "cursor", {"mini"}, T0)
                self.assertIsNone(jobs.board_claim(j, "cursor", T0))
                st = json.loads((films / "022_Sun" / "status.json").read_text())
                self.assertEqual(st["claims"][0]["by"], "cursor")
                self.assertIn("J0001", st["claims"][0]["note"])
                jobs.do_done(j, "cursor", "up", T0 + MIN)
                jobs.board_release(j, "cursor", "review")
                st = json.loads((films / "022_Sun" / "status.json").read_text())
                self.assertEqual((st["claims"], st["stages"]["edit"]["state"]), ([], "review"))
            finally:
                studio.FILMS = old


    def test_a_film_job_is_filed_under_the_channel_its_title_names(self):
        # J7045 (25 Dec 2026): "WW2 010: import ..." with no repo was filed as an Orbit film 010, and every claim failed.
        d = {"next_id": 1, "jobs": []}
        add = lambda title, **k: jobs.do_add(d, title=title, needs="mini", body="", by="claude", at=T0, stage="upload", **k)
        self.assertEqual(add("WW2 010: import the 48-hour Studio read", film="010")["repo"], "ww2")
        self.assertEqual(add("HOS 011 Anesthesia: title", film="011", repo="owb")["repo"], "hos")
        self.assertEqual(add("OWB 033 Uranus: upload", film="033")["repo"], "owb")
        self.assertEqual(add("Uranus: upload", film="033")["repo"], "owb")
        self.assertEqual(add("WW2 010: read", film="010", repo="ww2")["repo"], "ww2")

    def test_a_film_with_no_board_folder_never_blocks_the_job(self):
        with tempfile.TemporaryDirectory() as tmp:
            old, studio.FILMS = studio.FILMS, pathlib.Path(tmp)
            try:
                d = queue(("mini", "import a read", {"film": "010", "stage": "upload", "repo": "owb"}))
                j = jobs.do_next(d, "cursor", {"mini"}, T0)
                self.assertEqual(j["id"], "J0001")
                self.assertTrue(jobs.on_board(j))
                self.assertIsNone(jobs.board_claim(j, "cursor", T0))
                self.assertIsNone(jobs.film_status_path(j))
                jobs.check_board_completion(j, "")
                jobs.board_release(j, "cursor", "review")
                self.assertEqual(list(pathlib.Path(tmp).iterdir()), [])
            finally:
                studio.FILMS = old

    def test_foreign_qualified_identity_never_reads_or_writes_board(self):
        job = {"repo": "owb", "film": "WW2:003", "stage": "script"}
        with mock.patch.object(studio, "film_dir") as resolve, mock.patch.object(studio, "save") as save:
            self.assertFalse(jobs.on_board(job))
            self.assertIsNone(jobs.film_status_path(job))
            self.assertIsNone(jobs.board_claim(job, "macbook", T0))
            jobs.board_release(job, "macbook", "review")
            jobs.check_board_completion(job, "evidence")
            resolve.assert_not_called()
            save.assert_not_called()
        with mock.patch.object(jobs, "film_folder_under") as folders:
            self.assertEqual(jobs.job_film_number(job), "")
            self.assertFalse(jobs.media_reachable(dict(job, body="/tmp/existing.mp4")))
            folders.assert_not_called()

    def test_all_registered_channel_identities_stay_in_their_channel(self):
        for channel in jobs.channels.all_channels():
            slug, label = channel["slug"], channel["label"]
            with self.subTest(channel=slug):
                job = {"repo": slug, "film": label + ":003", "stage": "script"}
                self.assertEqual(jobs.job_film_identity(job), (slug, "003"))
                self.assertEqual(jobs.job_film_number(job), "003")
                self.assertEqual(jobs.on_board(job), slug == jobs.channels.board_channel())
                with mock.patch.object(jobs, "studio_live_projects", return_value=pathlib.Path("/unused")) as root, \
                        mock.patch.object(jobs, "film_folder_under", return_value=pathlib.Path("/unused/003_Film")):
                    self.assertTrue(jobs.media_reachable(job))
                    root.assert_called_once_with(slug)
                if slug != jobs.channels.board_channel():
                    with mock.patch.object(studio, "save") as save:
                        jobs.board_claim(job, "macbook", T0)
                        jobs.board_release(job, "macbook", "review")
                        jobs.check_board_completion(job, "evidence")
                        save.assert_not_called()

    def test_unknown_prefix_and_foreign_text_have_no_film_target(self):
        self.assertIsNone(jobs.job_film_identity({"repo": "owb", "film": "UNKNOWN:003"}))
        self.assertEqual(jobs.job_film_number({"repo": "owb", "title": "Work WW2:003"}), "")
        self.assertEqual(jobs.job_film_number({"repo": "owb", "film": "OWB:J01"}), "J01")

    def test_follow_up_work_never_reopens_a_finished_stage(self):
        with tempfile.TemporaryDirectory() as tmp:
            films = pathlib.Path(tmp)
            (films / "024_Light").mkdir()
            (films / "024_Light" / "status.json").write_text(json.dumps(
                {"film": "024", "stages": {"edit": {"state": "done", "ref": "upload done"}}, "claims": []}))
            old = studio.FILMS
            studio.FILMS = films
            try:
                d = queue(("mini", "024 muons Short v01: review the cut", {"film": "024", "stage": "edit"}))
                j = jobs.do_next(d, "macbook-2", {"mini"}, T0)
                self.assertIsNone(jobs.board_claim(j, "macbook-2", T0))
                jobs.board_release(j, "macbook-2", "blocked")
                st = json.loads((films / "024_Light" / "status.json").read_text())
                self.assertEqual((st["stages"]["edit"]["state"], st["claims"]), ("done", []))
            finally:
                studio.FILMS = old


class PlainSummary(unittest.TestCase):
    """Ben, 6 Nov 2026: a brief plain-English line on each job card."""

    def test_own_line_wins_then_title_rules_then_kind(self):
        self.assertEqual(jobs.plain_summary({"title": "x", "plain": "Counting views"}), "Counting views")
        self.assertIn("YouTube numbers", jobs.plain_summary({"title": "URG-OWB-2: monthly Studio Reach window capture",
                                                              "kind": "assembly"}))
        self.assertEqual(jobs.plain_summary({"title": "Backlog OWB: next Short cut from a locked long (existing VO + picture only)"}),
                         "Making or fixing a Short")
        self.assertIn("end screen", jobs.plain_summary({"title": "027 Shorts: set Related video to the long"}))
        self.assertEqual(jobs.plain_summary({"title": "verify condition for J0978", "kind": "review"}),
                         "Checking whether a waiting job can start yet")
        self.assertTrue(jobs.plain_summary({"title": "Review J2143: 031 thumbs", "kind": "review"}).startswith("Checking someone"))
        self.assertEqual(jobs.plain_summary({"title": "zzz", "kind": "vo"}), "Recording or checking the voice-over")
        self.assertEqual(jobs.plain_summary({"title": "zzz"}), "A studio task")

    def test_add_takes_a_plain_line(self):
        self.assertIn("--plain", jobs.__dict__["main"].__code__.co_consts.__repr__() + open(jobs.__file__).read())


class Progress(unittest.TestCase):
    """Ben, 11 Oct 22:09: % done on the board comes from `jobs.py progress <id> --step k --of n`."""

    def test_records_steps_and_logs_them(self):
        d = queue(("mini", "edit fixes", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        jobs.do_progress(j, "cursor", 3, 8, T0 + 10 * MIN, note="grade done")
        self.assertEqual(j["progress"], {"step": 3, "of": 8, "at": "2026-10-07T12:10Z", "by": "cursor", "note": "grade done"})
        self.assertEqual(j["history"][-1]["what"], "step 3 of 8 done: grade done")

    def test_named_steps_are_kept_until_the_step_count_changes(self):
        # Ben, 23 Nov 2026: the board lists which steps are left.
        d = queue(("mini", "edit fixes", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        jobs.do_progress(j, "cursor", 0, 3, T0 + MIN, plan="check brief | fix photos | final gates")
        self.assertEqual(j["progress"]["plan"], ["check brief", "fix photos", "final gates"])
        jobs.do_progress(j, "cursor", 1, 3, T0 + 2 * MIN, note="brief checked")
        self.assertEqual(j["progress"]["plan"], ["check brief", "fix photos", "final gates"])
        jobs.do_progress(j, "cursor", 1, 4, T0 + 3 * MIN)
        self.assertNotIn("plan", j["progress"])
        with self.assertRaises(ValueError):
            jobs.do_progress(j, "cursor", 1, 4, T0 + 4 * MIN, plan="only | three | names")
        with self.assertRaises(ValueError):
            jobs.do_progress(j, "cursor", 1, 2, T0 + 4 * MIN, plan="ok | " + "x" * 81)

    def test_progress_links_a_shared_job_without_completing_a_film_stage(self):
        d = queue(("mini", "Teaching overlays", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        jobs.do_progress(j, "cursor", 2, 4, T0 + MIN, films="owb:028,OWB:029,OWB:028")
        self.assertEqual(j["taskKeys"], ["OWB:028", "OWB:029"])
        self.assertEqual(j["status"], "claimed")
        self.assertEqual(j.get("stage", ""), "")
        jobs.do_release(j, "cursor", "pause", T0 + 2 * MIN)
        self.assertEqual(j["taskKeys"], ["OWB:028", "OWB:029"])

    def test_bad_film_link_does_not_modify_recorded_progress(self):
        d = queue(("mini", "Teaching overlays", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        baseline = dict(j["progress"])
        with self.assertRaises(ValueError):
            jobs.do_progress(j, "cursor", 1, 4, T0 + MIN, films="006")
        self.assertNotIn("taskKeys", j)
        self.assertEqual(j["progress"], baseline)

    def test_kept_across_a_release_and_cleared_on_reopen(self):
        d = queue(("mini", "edit fixes", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        jobs.do_progress(j, "cursor", 1, 4, T0 + MIN)
        jobs.do_release(j, "cursor", "stopping point", T0 + 2 * MIN)
        self.assertEqual(j["progress"]["step"], 1)
        jobs.do_progress(j, "cursor", 2, 4, T0 + 3 * MIN)   # between steps, the job is open: still allowed
        self.assertEqual(j["progress"]["step"], 2)
        j2 = jobs.do_next(d, "chief", {"mini"}, T0 + 4 * MIN)
        jobs.do_done(j2, "chief", "ok", T0 + 5 * MIN)
        jobs.do_reopen(j2, "claude", "again", T0 + 6 * MIN)
        self.assertNotIn("progress", j2)

    def test_rejects_bad_steps_and_someone_elses_claim(self):
        d = queue(("mini", "edit fixes", {}))
        j = jobs.do_next(d, "cursor", {"mini"}, T0)
        for step, of in ((5, 4), (-1, 4), (0, 0)):
            with self.assertRaises(ValueError):
                jobs.do_progress(j, "cursor", step, of, T0)
        with self.assertRaises(ValueError):
            jobs.do_progress(j, "chief", 1, 4, T0)
        with self.assertRaises(ValueError):
            jobs.do_progress(j, "", 1, 4, T0)
        jobs.do_done(j, "cursor", "ok", T0)
        with self.assertRaises(ValueError):
            jobs.do_progress(j, "cursor", 4, 4, T0)

    def test_cli_progress(self):
        d = queue(("mini", "edit fixes", {}))
        jobs.do_next(d, "cursor", {"mini"}, T0)
        saved = []
        with tempfile.TemporaryDirectory() as tmp:
            old = (jobs.load, jobs.save, jobs.QUEUE, jobs.JOBS_MD, jobs.publish_board, jobs.heartbeat)
            jobs.load, jobs.save = (lambda *a: d), (lambda data, *a: saved.append(data))
            jobs.QUEUE = pathlib.Path(tmp) / "queue.json"   # the real archive must not decide a test job's fate
            jobs.JOBS_MD, jobs.publish_board, jobs.heartbeat = pathlib.Path(tmp) / "JOBS.md", (lambda: None), (lambda a: None)
            try:
                rc = jobs.main(["progress", "J0001", "--agent", "cursor", "--step", "2", "--of", "5"])
            finally:
                jobs.load, jobs.save, jobs.QUEUE, jobs.JOBS_MD, jobs.publish_board, jobs.heartbeat = old
        self.assertEqual(rc, 0)
        self.assertEqual(saved[0]["jobs"][0]["progress"]["step"], 2)


class NotBefore(unittest.TestCase):
    """--not-before (Chief, 12 Oct 2026): London time in, UTC stored; nobody is handed the job early, relay included."""
    def test_london_time_is_stored_as_utc(self):
        self.assertEqual(jobs.parse_not_before("2026-10-12 09:00"), "2026-10-12T08:00Z")  # BST
        self.assertEqual(jobs.parse_not_before("2026-12-01 09:00"), "2026-12-01T09:00Z")  # GMT
        self.assertEqual(jobs.parse_not_before(""), "")
        with self.assertRaises(ValueError):
            jobs.parse_not_before("12 Oct 09:00")

    def test_explicit_date_hold_is_preserved(self):
        """Deadline-first dispatch preserves recorded external date holds; it does not create start schedules."""
        d = queue(("mini", "flow balance", {}), ("mini", "later job", {}))
        d["jobs"][0]["not_before"] = "2099-01-01T09:00Z"  # an old field left on a job
        self.assertFalse(jobs.claimable(d, d["jobs"][0], jobs.MINI_NEEDS, T0, "cursor"))
        with self.assertRaises(ValueError):
            jobs.do_add(d,title="bad",needs="mini",body="",by="chief",at=T0,not_before="2026-10-07 14:00")
        self.assertNotIn("starts",jobs.render(d,T0))

    def test_released_job_goes_behind_other_ready_work(self):
        d = queue(("mini", "poll", {}), ("mini", "real work", {}))
        jobs.log(d["jobs"][0], T0, "cursor", "released: retry later")
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0)["id"], "J0002")

    def test_backlog_tier_runs_last(self):
        d = queue(("mini", "growth", {}), ("mini", "pipeline", {}))
        d["jobs"][0]["backlog"] = "owb-ideas"
        self.assertEqual(jobs.do_next(d, "cursor", {"mini"}, T0)["id"], "J0002")

class HandBack(unittest.TestCase):
    """Ben, 14 Oct 2026: when Claude is back online, its work switches back to it."""
    def test_an_unstarted_rerouted_job_goes_back(self):
        import datetime as _dt
        at = _dt.datetime(2026, 10, 14, 22, 0, tzinfo=_dt.timezone.utc)
        job = {"id": "J0900", "needs": "cloud", "status": "open", "by": "", "kind": "review", "history": []}
        jobs.do_reroute(job, "relay", "cursor", "cursor-claude-opus-5-5", "Claude out", at)
        self.assertEqual((job["needs"], job["for"]), ("mini", "cursor"))
        jobs.do_handback(job, "relay", "Claude is back online", at)
        self.assertEqual(job["needs"], "cloud")
        self.assertNotIn("for", job)
        self.assertNotIn("model", job)
        self.assertNotIn("rerouted_from", job)

    def test_a_started_one_stays_with_the_stand_in(self):
        import datetime as _dt
        at = _dt.datetime(2026, 10, 14, 22, 0, tzinfo=_dt.timezone.utc)
        job = {"id": "J0901", "needs": "cloud", "status": "open", "by": "", "kind": "review", "history": []}
        jobs.do_reroute(job, "relay", "codex", "gpt-6-astra", "Claude out", at)
        job.update(status="claimed", by="codex")
        with self.assertRaises(ValueError):
            jobs.do_handback(job, "relay", "", at)

    def test_cloud_only_job_refuses_reroute_and_accepts_metadata_pin(self):
        import datetime as _dt
        at = _dt.datetime(2026, 11, 20, 23, 0, tzinfo=_dt.timezone.utc)
        pinned = {"id": "J3231", "needs": "cloud", "cloud_only": True, "status": "open", "by": "", "kind": "review", "history": []}
        with self.assertRaises(ValueError):
            jobs.do_reroute(pinned, "relay", "gemini", "gemini-argon", "Claude out", at)
        d = {"jobs": [{"id": "J3231", "needs": "mini", "for": "gemini", "status": "blocked", "by": "macbook-2",
                       "kind": "review", "rerouted_from": {"needs": "cloud", "for": "", "model": ""}, "history": []}]}
        with mock.patch.object(jobs.chief_relay, "is_elected_chief", return_value=True):
            jobs.apply_metadata(d, [{"id": "J3231", "cloud_only": True}], "gemini", at)
        self.assertTrue(d["jobs"][0]["cloud_only"])
        with mock.patch.object(jobs.chief_relay, "elected_for", return_value=True):
            jobs.do_reopen(d["jobs"][0], "gemini", "hand back to Claude cloud", at)
        jobs.do_handback(d["jobs"][0], "gemini", "vidIQ requires Claude cloud", at)
        self.assertEqual(d["jobs"][0]["needs"], "cloud")
        self.assertTrue(d["jobs"][0]["cloud_only"])
        self.assertNotIn("for", d["jobs"][0])
        self.assertNotIn("rerouted_from", d["jobs"][0])


class MiniOnlyPin(unittest.TestCase):
    """The Chief can pin a Studio job to the Mini (10 Nov 2026: removing playlists cannot be undone)."""

    def test_a_pinned_job_is_never_the_macbooks(self):
        job = {"id": "J9", "needs": "mini", "kind": "studio", "repo": "owb", "title": "Studio: remove six playlists",
               "body": "In Orbit Studio, remove the playlists."}
        with mock.patch.dict(os.environ, {"MACBOOK_CDP": "9223,9222"}):
            self.assertTrue(jobs.macbook_studio_ok(job, job["title"] + " " + job["body"]))
            self.assertTrue(jobs.macbook_portable(job))
            pinned = dict(job, mini_only=True)
            self.assertFalse(jobs.macbook_studio_ok(pinned, job["title"] + " " + job["body"]))
            self.assertFalse(jobs.macbook_portable(pinned))
            board_job = {"id": "J10", "needs": "mini", "kind": "studio", "repo": "owb",
                         "title": "Board: the Mini cannot read Ben's ticks",
                         "body": "board_publish.py reads /api/checks and studio-kanban.pages.dev."}
            self.assertFalse(jobs.macbook_studio_ok(board_job, board_job["title"] + " " + board_job["body"]))
            self.assertFalse(jobs.macbook_portable(board_job))



class MacBookSpinning(unittest.TestCase):
    """29 Dec 2026: the MacBook claimed and released one job 16 times in a night without a new step."""

    def job(self, *whats, by="macbook"):
        return {"id": "J9", "needs": "mini", "kind": "review", "repo": "owb", "status": "open", "title": "Review a script",
                "body": "Read the script.", "history": [{"at": f"2026-12-29T02:{i:02}Z", "by": by, "what": w} for i, w in enumerate(whats)]}

    def test_three_hand_backs_with_no_new_step_leave_it_to_the_mini(self):
        at = dt.datetime(2026, 12, 29, 3, 0, tzinfo=dt.timezone.utc)
        lap = ("claimed", "step 1 of 3 done", "released: preflight only")
        spun = self.job(*lap, *lap, *lap)
        self.assertFalse(jobs.macbook_spinning(self.job(*lap, *lap), at))
        self.assertTrue(jobs.macbook_spinning(spun, at))
        for agent, can, wanted in (("macbook", {"macbook", "any"}, False), ("codex", jobs.MINI_NEEDS, True)):
            self.assertEqual(jobs.claimable({"jobs": [spun]}, spun, can, at, agent), wanted, agent)
        self.assertFalse(jobs.macbook_spinning(spun, at + dt.timedelta(hours=12)))   # rested: it may try again

    def test_progress_a_new_brief_or_another_worker_does_not_count(self):
        at = dt.datetime(2026, 12, 29, 3, 0, tzinfo=dt.timezone.utc)
        moving = [w for k in (1, 2, 3, 4) for w in ("claimed", f"step {k} of 5 done", "released")]
        self.assertFalse(jobs.macbook_spinning(self.job(*moving), at))
        self.assertFalse(jobs.macbook_spinning(self.job(*["released"] * 5, "reopened: new brief", "released"), at))
        self.assertFalse(jobs.macbook_spinning(self.job(*["released"] * 5, by="codex"), at))


class OnlyBensCalls(unittest.TestCase):
    """Ben, 5 Nov 2026: "Nothing should need me apart from watching the video." J1755 had parked a private watch-copy
    upload for him."""

    def test_a_needs_ben_block_that_isnt_his_call_goes_to_the_chief(self):
        d = queue(("mini", "deliver", {}))
        j = jobs.do_next(d, "codex", {"mini"}, T0)
        jobs.do_block(j, "codex", "needs Ben OK to upload approved master to existing R2 watch store", T0 + MIN)
        self.assertTrue(j["result"].startswith("parked for Chief:"))
        self.assertNotEqual((j.get("hold") or {}).get("type"), "ben")

    def test_his_watch_money_and_logins_still_reach_him(self):
        for reason in ("needs Ben to watch v04 and give timestamp notes", "needs Ben OK to spend £12 on credits",
                       "waiting for Ben: Studio sign-in expired"):
            d = queue(("mini", "x", {}))
            j = jobs.do_next(d, "codex", {"mini"}, T0)
            jobs.do_block(j, "codex", reason, T0 + MIN)
            self.assertFalse(j["result"].startswith("parked for Chief"), reason)

    def test_a_job_for_ben_must_be_one_of_his_calls(self):
        with self.assertRaises(ValueError):
            queue(("ben", "Approve the R2 upload of the v03 master", {}))
        self.assertEqual(queue(("ben", "Watch 032 v04 (final watch)", {}))["jobs"][0]["needs"], "ben")
        self.assertFalse(jobs.ben_gate("upload to the watch store"))


class MacBookTakesTextJobs(unittest.TestCase):
    """Ben, 5 Nov 2026: the MacBook takes Mini jobs that don't need the Mini.
    6 Nov 2026: prohibition clauses and ordinary English must not look Mini-only."""

    def test_text_and_code_jobs_are_portable_media_and_mini_tools_are_not(self):
        d = queue(("mini", "Journey film 01: plan and linking script", {"kind": "script", "for_agent": "gemini"}),
                  ("mini", "encode long first-30s rules into the gates", {}),
                  ("mini", "032 picture: harvest stills", {"kind": "assembly", "film": "032", "stage": "picture"}),
                  ("mini", "Review the thumbnail concepts", {"kind": "review"}),
                  ("mini", "OWB series playlists + end screens", {"kind": "studio"}),
                  ("mini", "Review the Shorts copy", {"kind": "review"}))
        d["jobs"][5]["body"] = "files in /Users/benjaminoats/_desk/cache/J1/"
        self.assertEqual([jobs.macbook_portable(j, d) for j in d["jobs"]], [True, True, False, False, False, False])

    def test_a_text_job_rerouted_to_the_minis_claude_code_is_still_portable(self):
        # 9 Nov 2026: the relay hands Claude jobs to `claudecode` when Codex/Cursor are out; the MacBook has Claude Code.
        d = queue(("mini", "Journey film 01: plan and linking script", {"kind": "script", "for_agent": "claudecode"}))
        self.assertTrue(jobs.macbook_portable(d["jobs"][0], d))

    def test_studio_jobs_go_to_the_macbook_only_while_its_channels_studio_browser_is_up(self):
        # Ben, 9 Nov 2026: signed into Studio for both channels on the MacBook.
        d = queue(("mini", "Nearest Star long: add end screen and pinned comment in Studio", {"kind": "studio"}),
                  ("mini", "Nearest Star Short: upload it and schedule it", {"kind": "studio"}),
                  ("mini", "Franklin long: pinned comment once public", {"kind": "studio", "repo": "hos"}))
        with mock.patch.dict(os.environ, {"MACBOOK_CDP": ""}):
            self.assertEqual([jobs.macbook_portable(j, d) for j in d["jobs"]], [False, False, False])
        with mock.patch.dict(os.environ, {"MACBOOK_CDP": "9223"}):  # Orbit's Studio only
            self.assertEqual([jobs.macbook_portable(j, d) for j in d["jobs"]], [True, False, False])
        with mock.patch.dict(os.environ, {"MACBOOK_CDP": "9223,9222"}):  # uploads stay on the Mini
            self.assertEqual([jobs.macbook_portable(j, d) for j in d["jobs"]], [True, False, True])

    def test_cloudflare_pages_and_wrangler_jobs_stay_on_the_mini_even_when_studio_cdp_is_up(self):
        # J2714 (14 Nov 2026): Cloudflare Pages / wrangler deploy jobs use kind=studio for the Studio board,
        # but wrangler login and studio-kanban keys live on the Mini only, never in the MacBook's Studio Chrome.
        d = queue(("mini", "Move the Studio board from Vercel to Cloudflare Pages on the free plan",
                   {"kind": "studio", "for_agent": "cursor"}),
                  ("mini", "Nearest Star long: add end screen in Studio (do not run wrangler pages deploy)",
                   {"kind": "studio", "for_agent": "cursor"}))
        d["jobs"][0]["body"] = "Run build.py, then wrangler pages deploy dist --project-name studio-kanban."
        with mock.patch.dict(os.environ, {"MACBOOK_CDP": "9223,9222"}):
            self.assertEqual([jobs.macbook_portable(j, d) for j in d["jobs"]], [False, True])

    def test_topic_wave_jobs_stay_on_the_mini_for_review_and_studio_even_when_cdp_is_up(self):
        # J6976 (24 Dec 2026): pre-air lane checks (J6770/J6771) require scripts/topic_wave.py (YouTube Data API
        # credentials in 07_Content-Ops/.env and shared 3,000-unit daily quota ledger on the Mac Mini).
        d = queue(
            ("mini", "HOS 013: 29 December pre-air lane check",
             {"kind": "review", "repo": "hos", "film": "013", "stage": "upload"}),
            ("mini", "HOS 013: pre-air Studio check with topic_wave.py",
             {"kind": "studio", "repo": "hos", "film": "013", "stage": "upload"}),
            ("mini", "HOS 013: Studio schedule and topic_wave review",
             {"kind": "review", "repo": "hos", "film": "013", "stage": "upload"}),
            ("mini", "WW2 019: pre-air lane check via topic_wave",
             {"kind": "review", "repo": "ww2", "film": "019", "stage": "upload"}),
            ("mini", "Nearest Star long: add end screen in Studio (do not run topic_wave.py)",
             {"kind": "studio"}),
        )
        d["jobs"][0]["body"] = "Reading the lane from topic_wave.py (read only, never --write)."
        d["jobs"][1]["body"] = "Verify schedule in Studio and run scripts/topic_wave.py --topic HOS:013."
        d["jobs"][2]["body"] = "Check YouTube Studio schedule and run scripts/topic_wave.py."
        d["jobs"][3]["body"] = "Run topic_wave for the 48-hour lane check."
        d["jobs"][4]["body"] = "Add end screen in Studio; do not run topic_wave.py."
        for cdp in ("", "9223,9222"):
            with mock.patch.dict(os.environ, {"MACBOOK_CDP": cdp}):
                self.assertFalse(jobs.macbook_portable(d["jobs"][0], d), f"review topic_wave.py CDP={cdp}")
                self.assertFalse(jobs.macbook_portable(d["jobs"][1], d), f"studio topic_wave.py CDP={cdp}")
                self.assertFalse(jobs.macbook_portable(d["jobs"][2], d), f"review+Studio topic_wave.py CDP={cdp}")
                self.assertFalse(jobs.macbook_portable(d["jobs"][3], d), f"review topic_wave CDP={cdp}")
                self.assertEqual(jobs.macbook_portable(d["jobs"][4], d), bool(cdp), f"prohibition CDP={cdp}")
        for pat in (jobs.MINI_HARD, jobs.MINI_ONLY, jobs.STUDIO_BLOCK):
            self.assertTrue(pat.search("scripts/topic_wave.py"))
            self.assertTrue(pat.search("run topic_wave"))
            self.assertFalse(pat.search("topic_wave_helper"))

    def test_the_macbook_claims_a_portable_mini_job_and_the_mini_still_can(self):
        d = queue(("mini", "Journey film 01: plan and linking script", {"kind": "script", "for_agent": "gemini"}))
        j = d["jobs"][0]
        self.assertTrue(jobs.claimable(d, j, {"macbook", "any"}, T0, "macbook"))
        self.assertEqual(jobs.do_next(d, "macbook", {"macbook", "any"}, T0)["id"], j["id"])
        self.assertEqual((j["needs"], j["for"]), ("mini", "gemini"))  # the job itself is unchanged

    def test_a_picture_review_stays_on_the_mini(self):
        d = queue(("mini", "031 picture: build stills", {"kind": "assembly", "film": "031", "stage": "picture"}),
                  ("mini", "Watch the 031 stills before the cut", {"kind": "review"}))
        d["jobs"][1]["recheck_of"] = "J0001"
        self.assertFalse(jobs.macbook_portable(d["jobs"][1], d))

    def test_condition_checks_and_records_reviews_are_portable(self):
        # 20 Nov 2026: a needs=mini job that needs nothing Mini-only is the MacBook's.
        # A condition check is records work even when the job it checks is picture or Studio.
        d = queue(("mini", "031 picture: build stills", {"kind": "assembly", "film": "031", "stage": "picture"}),
                  ("mini", "Verify condition for J0001", {"kind": "review"}),
                  ("mini", "Records-only review of the ledger", {"kind": "review"}))
        d["jobs"][1]["recheck_of"] = "J0001"
        self.assertTrue(jobs.macbook_portable(d["jobs"][1], d))
        self.assertTrue(jobs.claimable(d, d["jobs"][1], {"macbook", "any"}, T0, "macbook"))
        self.assertTrue(jobs.macbook_portable(d["jobs"][2], d))

    def test_the_verifier_records_an_unmet_condition_but_never_releases_it(self):
        # 27 Nov 2026: 89 verifications in three days; every UNMET one was parked for the Chief, who alone could
        # record it. The job's own verifier now records "still unmet" (the hold stays, its next check moves).
        parent = {"id": "J0001", "status": "blocked", "by": "codex", "history": [],
                  "hold": {"type": "capability", "condition": "needs audio", "check_at": T0.isoformat(), "requires": ["audio_input"]}}
        later = (T0 + dt.timedelta(hours=6)).isoformat()
        hold = {"type": "capability", "condition": "still no audio reviewer", "check_at": later, "requires": ["audio_input"]}
        with mock.patch.object(jobs.chief_relay, "elected_for", return_value=False):
            with self.assertRaisesRegex(ValueError, "holder or elected Chief"):
                jobs.set_wait(dict(parent), "gemini", T0, hold, recheck="J0002")
            jobs.set_wait(parent, "gemini", T0, hold, recheck="J0002", verifier=True)
        self.assertEqual(parent["status"], "blocked")
        self.assertEqual(parent["hold"]["condition"], "still no audio reviewer")
        self.assertEqual(parent["hold"]["last_recheck"], "J0002")

    def test_elected_chief_holds_an_open_job_without_weakening_capabilities(self):
        # J7628: J7625 was reopened only to transfer ownership, leaving an open, untyped audio_input gate. `wait`
        # refused open jobs, so the elected Chief could not restore its typed hold.
        later = (T0 + dt.timedelta(hours=6)).isoformat()
        hold = {"type": "capability", "condition": "independent audio_input listening review", "check_at": later,
                "requires": ["audio_input"]}
        def job():
            return {"id": "J0001", "status": "open", "by": "", "history": [], "required_capabilities": ["audio_input", "x"]}
        with mock.patch.object(jobs.chief_relay, "elected_for", return_value=False):
            with self.assertRaisesRegex(ValueError, "claimed or blocked"):
                jobs.set_wait(job(), "gemini", T0, hold)
        with mock.patch.object(jobs.chief_relay, "elected_for", return_value=True):
            with self.assertRaisesRegex(ValueError, "claimed or blocked"):
                jobs.set_wait(job(), "relay", T0, hold)
            j = job()
            jobs.set_wait(j, "codex", T0, hold)
        self.assertEqual((j["status"], j["by"]), ("blocked", "codex"))
        self.assertEqual(j["hold"]["type"], "capability")
        self.assertEqual(j["hold"]["requires"], ["audio_input"])
        self.assertEqual(j["required_capabilities"], ["audio_input", "x"])
        self.assertIn("held by elected Chief", j["history"][0]["what"])
        self.assertTrue(jobs.workflow.external_hold(j, T0))

    def test_chief_metadata_holds_open_jobs_and_excludes_the_producer(self):
        d = queue(("mini", "narration take", {}), ("mini", "independent listening check", {}))
        later = (T0 + dt.timedelta(hours=6)).isoformat()
        entries = [{"id": "J0001", "hold": {"type": "capability", "condition": "independent audio_input review",
                                            "check_at": later, "requires": ["audio_input"]}},
                   {"id": "J0002", "excluded_agents": ["gemini", " "]}]
        with mock.patch.object(jobs.chief_relay, "is_elected_chief", return_value=True), \
                mock.patch.object(jobs.chief_relay, "elected_for", return_value=True):
            jobs.apply_metadata(d, entries, "codex", T0)
        parent, review = d["jobs"]
        self.assertEqual(parent["status"], "blocked")
        self.assertEqual(parent["hold"]["requires"], ["audio_input"])
        self.assertEqual(review["excluded_agents"], ["gemini"])
        self.assertFalse(jobs.workflow.claimable(review, d["jobs"], T0, "gemini", "", {"mini"}))
        self.assertTrue(jobs.workflow.claimable(review, d["jobs"], T0, "cursor", "", {"mini"}))
        self.assertIsNone(jobs.do_next(d, "gemini", {"mini"}, T0, job_id="J0002"))

    def test_relay_metadata_still_skips_open_holds(self):
        d = queue(("mini", "narration", {}))
        entries = [{"id": "J0001", "hold": {"type": "capability", "condition": "audio", "check_at": T0.isoformat(),
                                            "requires": ["audio_input"]}}]
        jobs.apply_metadata(d, entries, "relay", T0)
        self.assertEqual(d["jobs"][0]["status"], "open")
        self.assertNotIn("hold", d["jobs"][0])

    def test_mini_only_tools_keep_a_condition_check_on_the_mini(self):
        for body in ("Mint the next Veo take if the condition holds.",
                     "Call ElevenLabs under the desk-lock if the stem is missing.",
                     "The Mini worktree is still in progress.",
                     "Read the Mini-only token and upload the package."):
            d = queue(("mini", "Verify condition for J0001", {"kind": "review"}))
            d["jobs"][0]["body"] = body
            d["jobs"][0]["recheck_of"] = "J0001"
            self.assertFalse(jobs.macbook_portable(d["jobs"][0], d), body)

    def test_an_open_reroute_is_claimable_by_cursor_or_a_macbook(self):
        # 20 Nov 2026: a chain walk does not pin for= to the next agent.
        script = {"id": "J0902", "needs": "cloud", "status": "open", "by": "", "kind": "script", "history": []}
        jobs.do_reroute(script, "relay", "gemini", "gemini-argon", "Claude out", T0, open_claim=True)
        self.assertNotIn("for", script)
        self.assertNotIn("model", script)
        self.assertTrue(script.get("open_claim"))
        self.assertEqual(script["needs"], "mini")
        d = {"jobs": [script]}
        self.assertTrue(jobs.claimable(d, script, {"mini", "any"}, T0, "cursor"))
        self.assertTrue(jobs.claimable(d, script, {"macbook", "any"}, T0, "macbook"))
        chart = {"id": "J0903", "needs": "mini", "status": "open", "by": "", "kind": "chart", "history": []}
        jobs.do_reroute(chart, "relay", "cursor", "", "Codex out", T0, open_claim=True)
        d2 = {"jobs": [chart]}
        self.assertTrue(jobs.claimable(d2, chart, {"mini", "any"}, T0, "cursor"))
        self.assertFalse(jobs.claimable(d2, chart, {"macbook", "any"}, T0, "macbook-2"))
        with mock.patch.object(jobs.routing, "OUT", {"claude", "claudecode"}):
            self.assertFalse(jobs.claimable(d, script, {"mini", "any"}, T0, "claudecode"))

    def test_false_mini_only_hits_do_not_block_portable_text(self):
        # Observed 6 Nov 2026: English "flow", "cut-over", do-not-touch Buffer/NAS, and BUFFER_POSTS.json
        # wrongly made every open review look Mini-only.
        cases = [
            ("Review multi-channel plan: code and phases", "kind", "review",
             "channels plug in with their own rules and flow, and a third channel is coming."),
            ("Review multi-channel plan: risk and cut-over", "kind", "review",
             "What could stop the studio during phase 3 cut-over, and what is the undo?"),
            ("Cleanup audit: engine and tools", "kind", "review",
             "Never touch shipped films' outputs or anything on the NAS; propose archiving only with receipts."),
            ("Review Short candidate KEEP or FIX", "kind", "review",
             "Do not upload, swap, retitle, or change privacy, schedule, Buffer or UPLOADS. "
             "A KEEP still needs a separate authorised swap before YouTube changes."),
            ("Shorts slots for the Dec longs", "kind", "listing",
             "Check UPLOADS.json and BUFFER_POSTS.json for taken slots. No uploads."),
        ]
        for title, _, kind, body in cases:
            d = queue(("mini", title, {"kind": kind, "for_agent": "gemini"}))
            d["jobs"][0]["body"] = body
            self.assertTrue(jobs.macbook_portable(d["jobs"][0], d), title)
            self.assertFalse(jobs.mini_only_hit(title + " " + body), title)

    def test_true_mini_only_jobs_stay_on_the_mini(self):
        cases = [
            ("Verify condition: NAS mount", "kind", "review",
             "PR #532: /Volumes/shared is not mounted on the MacBook (mount has no files)."),
            ("Watch and listen review of the master", "kind", "review",
             "Full watch and listen review of J01_Journey_v01.mp4 before Ben's card."),
            ("Assemble Short cut with ffmpeg", "kind", "review",
             "Run ffmpeg to render the 9:16 cut from the locked stems."),
            ("Check Flow Veo credit then mint", "kind", "review",
             "Read the Flow credit, then mint the next Veo take on Chrome."),
            ("Review Codex allow-list on the Mini", "kind", "review",
             "Confirm the unattended Codex allow-list still matches docs/CODEX_ALLOWLIST.md."),
            ("Studio finish for 032", "kind", "review",
             "Open YouTube Studio and set the end screen plus Related video on the long."),
        ]
        for title, _, kind, body in cases:
            d = queue(("mini", title, {"kind": kind, "for_agent": "gemini"}))
            d["jobs"][0]["body"] = body
            self.assertFalse(jobs.macbook_portable(d["jobs"][0], d), title)
            self.assertTrue(jobs.mini_only_hit(title + " " + body), title)

    def test_addressed_codex_jobs_stay_off_the_macbook(self):
        d = queue(("mini", "Review multi-channel plan: code and phases (Codex)",
                   {"kind": "review", "for_agent": "codex"}))
        d["jobs"][0]["body"] = "Read the plan and write REVIEW.md. Text only; no Flow or Chrome."
        self.assertFalse(jobs.macbook_portable(d["jobs"][0], d))
        self.assertFalse(jobs.claimable(d, d["jobs"][0], {"macbook", "any"}, T0, "macbook"))

    def _studio_live(self, tmp, owb_films=("032_Titan",), hos_films=()):
        owb = pathlib.Path(tmp) / "orbit-with-ben" / "02_Video-Projects"
        hos = pathlib.Path(tmp) / "History Of Science" / "02_Video-Projects"
        for name in owb_films:
            (owb / name).mkdir(parents=True)
        for name in hos_films:
            (hos / name).mkdir(parents=True)
        return pathlib.Path(tmp)

    def test_each_channels_nas_folder_and_studio_port_come_from_its_settings(self):
        import channels
        for slug in channels.slugs():
            self.assertEqual(jobs.studio_live_projects(slug),
                             jobs.STUDIO_LIVE_ROOT / channels.nas_folder(slug) / "02_Video-Projects")
            # A channel may exist without a signed-in Studio browser. The manifest
            # contract makes this optional; absence must deny browser dispatch.
            port = channels.studio_port(slug)
            self.assertEqual(port, str((channels.get(slug).get("youtube") or {}).get("studio_port") or ""))
            if port:
                self.assertTrue(port.isdigit(), slug)
            else:
                with mock.patch.dict(os.environ, {"MACBOOK_CDP": "9222,9223,9224"}):
                    self.assertFalse(jobs.macbook_studio_ok(
                        {"repo": slug, "kind": "studio", "title": "Read YouTube Studio"},
                        "Read YouTube Studio"), slug)
        ports = [channels.studio_port(s) for s in channels.slugs() if channels.studio_port(s)]
        self.assertEqual(len(ports), len(set(ports)))  # two channels never share a Studio browser
        self.assertRegex(jobs.keys_example(), r"^[A-Z0-9]+:006 or [A-Z0-9]+:028,[A-Z0-9]+:029$")

    def test_missing_studio_port_never_borrows_another_channels_browser(self):
        import channels
        channel = {"slug": "test-channel", "youtube": {"id": "test-id"}}
        with mock.patch.object(channels, "get", return_value=channel), \
                mock.patch.object(channels, "of_job", return_value="test-channel"), \
                mock.patch.dict(os.environ, {"MACBOOK_CDP": "9222,9223,9224"}):
            self.assertEqual(channels.studio_port("test-channel"), "")
            self.assertFalse(jobs.macbook_studio_ok(
                {"repo": "test-channel", "kind": "studio"}, "Read YouTube Studio"))

    def test_a_job_added_with_no_channel_goes_to_the_default_channel(self):
        import channels
        d = queue(("mini", "tidy the cache", {}))
        self.assertEqual(d["jobs"][0]["repo"], channels.default())
        self.assertEqual(channels.default(), "owb")       # with or without a home channel (J2621)

    def test_harvest_assembly_watch_allowed_when_studio_live_media_exists(self):
        # Ben, 7 Nov 2026: MacBook takes shared-media jobs when /Volumes/data/studio-live has the film.
        with tempfile.TemporaryDirectory() as tmp:
            roots = self._studio_live(tmp, owb_films=("032_Titan",), hos_films=("008_Lightning-Franklin",))
            with patch.object(jobs, "STUDIO_LIVE_ROOT", roots):
                cases = [
                    ("032 picture: harvest stills", {"kind": "assembly", "film": "032", "stage": "picture"},
                     "Write pool JSON under the studio-live 032 folder; ffmpeg ok."),
                    ("032 assemble full rough v01", {"kind": "assembly", "film": "032", "stage": "edit"},
                     "Lay the cut from stems in 02_Video-Projects/032_Titan/07_Edit-Project/."),
                    ("Watch and listen review of 032 master", {"kind": "review", "film": "032", "stage": "edit"},
                     "Full watch and listen of 032_Titan_v01.mp4 before Ben's card."),
                    ("HOS 008: harvest stills for Franklin",
                     {"kind": "assembly", "film": "008", "stage": "picture", "repo": "hos"},
                     "Harvest plates into the HOS 008 working folder on studio-live."),
                ]
                for title, kw, body in cases:
                    d = queue(("mini", title, kw))
                    d["jobs"][0]["body"] = body
                    self.assertTrue(jobs.macbook_portable(d["jobs"][0], d), title)
                    self.assertTrue(jobs.claimable(d, d["jobs"][0], {"macbook", "any"}, T0, "macbook"), title)

    def test_harvest_assembly_watch_stay_mini_when_media_absent(self):
        with patch.object(jobs, "STUDIO_LIVE_ROOT", pathlib.Path("/no/such/studio-live")):
            for title, kw in (
                ("032 picture: harvest stills", {"kind": "assembly", "film": "032", "stage": "picture"}),
                ("032 assemble full rough v01", {"kind": "assembly", "film": "032", "stage": "edit"}),
                ("Watch and listen review of 032 master", {"kind": "review", "film": "032", "stage": "edit"}),
            ):
                d = queue(("mini", title, kw))
                d["jobs"][0]["body"] = "Media should be on studio-live; if missing leave for the Mini."
                self.assertFalse(jobs.macbook_portable(d["jobs"][0], d), title)

    def test_studio_buffer_playlist_package_stay_mini_hard_even_with_studio_live(self):
        with tempfile.TemporaryDirectory() as tmp:
            roots = self._studio_live(tmp, owb_films=("032_Titan",))
            with patch.object(jobs, "STUDIO_LIVE_ROOT", roots):
                cases = [
                    ("032 Studio finish before air", {"kind": "review", "film": "032", "stage": "upload"},
                     "Open YouTube Studio and set the end screen plus Related video."),
                    ("032 upload package and schedule", {"kind": "assembly", "film": "032", "stage": "upload"},
                     "Run youtube:package then upload to YouTube; mirror Buffer at publishAt."),
                    ("OWB series playlists + end screens", {"kind": "review", "film": "032", "stage": "upload"},
                     "Add the long to playlists and set end screens in Studio."),
                    ("032 Buffer mirror after hand upload", {"kind": "review", "film": "032", "stage": "upload"},
                     "Register the hand upload and create Buffer posts for Instagram."),
                ]
                for title, kw, body in cases:
                    d = queue(("mini", title, kw))
                    d["jobs"][0]["body"] = body
                    self.assertFalse(jobs.macbook_portable(d["jobs"][0], d), title)

    def test_existing_local_path_in_job_also_unlocks_shared_media(self):
        with tempfile.TemporaryDirectory() as tmp:
            cut = pathlib.Path(tmp) / "032_Titan_v01.mp4"
            cut.write_bytes(b"x")
            with patch.object(jobs, "STUDIO_LIVE_ROOT", pathlib.Path("/no/such/studio-live")):
                d = queue(("mini", "Watch and listen review of the master",
                           {"kind": "review", "film": "032", "stage": "edit"}))
                d["jobs"][0]["body"] = f"Full watch and listen of {cut} before Ben's card."
                self.assertTrue(jobs.macbook_portable(d["jobs"][0], d))

    def test_nas_flow_buffer_mentions_still_do_not_block_portable_text(self):
        # Regression guard for PR #597: soft service names inside prohibition notes stay portable.
        d = queue(("mini", "Review multi-channel plan: code and phases",
                   {"kind": "review", "for_agent": "gemini"}))
        d["jobs"][0]["body"] = (
            "Never touch the NAS working films or Buffer posts. "
            "channels plug in with their own rules and flow. "
            "Do not change Buffer or playlists. Text review only.")
        self.assertTrue(jobs.macbook_portable(d["jobs"][0], d))
        self.assertFalse(jobs.mini_only_hit(d["jobs"][0]["title"] + " " + d["jobs"][0]["body"]))


class QueueHoldsNoPrivateDetail(unittest.TestCase):
    """11 Nov 2026. The queue is public and is pushed to main with no review. Two tests fail on a personal email
    address or a private-network address anywhere in the repo, so one pasted `mount` line in a worker's result would
    turn every pull request red. The queue replaces such a detail as it is written."""
    AT = "@"   # test details are put together at run time, so none sits in this file

    @staticmethod
    def address(*parts):
        return ".".join(str(p) for p in parts)

    def saved(self, what):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "queue.json"
            jobs.save({"next_id": 2, "jobs": [{"id": "J0001", "title": "t", "status": "done",
                                              "history": [{"at": "x", "by": "codex", "what": what}]}]}, path)
            return path.read_text(), jobs.load(path)["jobs"][0]["history"][0]["what"]

    def test_a_result_line_with_an_address_and_an_email_is_replaced_as_it_is_written(self):
        a, e = self.address(192, 168, 1, 20), "someone" + self.AT + "gmail.com"
        text, what = self.saved(f"done: mounted from {a}:/volume1/data, signed in as {e}.")
        self.assertNotIn(a, text)
        self.assertNotIn(e, text)
        self.assertEqual(what, "done: mounted from <network address>:/volume1/data, signed in as <email address>.")

    def test_every_private_range_and_an_address_at_the_end_of_a_sentence(self):
        for parts in ((192, 168, 0, 9), (10, 0, 0, 5), (172, 16, 4, 1), (172, 31, 255, 9), (100, 64, 0, 1), (100, 127, 3, 3)):
            a = self.address(*parts)
            for line in (f"{a}", f"it answers at {a}.", f"ssh x{self.AT}{a}", f"({a})", f'"{a}"'):
                self.assertNotIn(a, self.saved(line)[1], line.replace(a, "<address>"))

    def test_what_is_not_private_is_left_exactly_as_written(self):
        for line in ("Co-Authored-By: Claude <noreply" + self.AT + "anthropic.com>", "press" + self.AT + "nasa.gov",
                     "the browser answers on " + self.address(127, 0, 0, 1) + ":9222", "Python 3.10.12, macOS 10.15, v10.2.3",
                     "10.5 s of 100.0% at 172.5 fps", "a public resolver at " + self.address(8, 8, 8, 8),
                     self.address(172, 32, 0, 1) + " and " + self.address(100, 128, 0, 1) + " are public"):
            self.assertEqual(self.saved(line)[1], line)

    def test_a_clean_queue_is_written_byte_for_byte_as_before(self):
        data = queue(("mini", "Sun 022 first cut", {}), ("cloud", "Review 022", {}))
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "queue.json"
            jobs.save(data, path)
            self.assertEqual(path.read_text(), json.dumps(data, indent=2, ensure_ascii=False) + "\n")

    def test_the_guard_replaces_everything_the_two_repo_tests_would_fail_on(self):
        import test_email_ratchet
        import test_no_private_network
        a, e = self.address, "someone" + self.AT
        lines = [a(192, 168, 1, 20), f"at {a(10, 1, 2, 3)}.", f"NFS `{a(172, 20, 0, 4)}:/volume1/data`", a(100, 100, 100, 100),
                 e + "gmail.com", e + "googlemail.com", e + "icloud.com", e + "proton.me", e + "yahoo.co.uk",
                 a(127, 0, 0, 1), a(8, 8, 8, 8), "noreply" + self.AT + "anthropic.com", "Python 3.10.12", "nothing here"]
        for line in lines:
            flagged = bool(test_email_ratchet.ADDRESS.search(line) or test_no_private_network.ADDRESS.search(line))
            self.assertEqual(jobs.scrub(line) != line, flagged, line[:6])
            self.assertFalse(test_email_ratchet.ADDRESS.search(jobs.scrub(line)) or test_no_private_network.ADDRESS.search(jobs.scrub(line)))


class PublishQueue(unittest.TestCase):
    def test_publish_job_is_pinned_and_duplicate_is_refused_in_transaction(self):
        data = {"next_id": 1, "jobs": []}
        def transaction(apply, message):
            job, error, touched = apply(data)
            return job, error
        argv = ["add", "--title", "Publish finished work", "--needs", "mini", "--by", "relay",
                "--for", "claudecode", "--mini-only", "--kind", "assembly",
                "--publish-key", "owb@a5f0ee514b", "--git"]
        with mock.patch.object(jobs, "with_git", side_effect=transaction), \
                mock.patch.object(jobs, "publish_board"), mock.patch("builtins.print"):
            self.assertEqual(jobs.main(argv), 0)
            self.assertEqual(jobs.main(argv), 1)
        self.assertEqual(len(data["jobs"]), 1)
        job = data["jobs"][0]
        self.assertEqual(job["for"], "claudecode")
        self.assertTrue(job["mini_only"])
        self.assertFalse(jobs.macbook_portable(job))
        self.assertEqual(job["publish_key"], "owb@a5f0ee514b")


class NextScanSkipsClosedRows(unittest.TestCase):
    """J6383 (18 Dec 2026): `jobs.py next` spun the CPU for 4-5 min. Every done Chief row (1,080 of 6,382) asked the
    Chief election, which re-read the 36 MB queue twice. Closed rows are never claimable, so they ask nothing, and one
    scan reads the leases, capability reports and acting Chief once, from the queue already in hand."""

    def chief_rows(self, *statuses):
        d = queue(*[("mini", f"Chief: decide {s}", {"kind": "chief"}) for s in statuses])
        for row, status in zip(d["jobs"], statuses):
            row["status"] = status
        return d

    def test_closed_chief_rows_never_ask_the_election_or_read_the_queue(self):
        d = self.chief_rows("done", "cancelled", "blocked")
        d["jobs"].append({**d["jobs"][0], "id": "J0099", "kind": "review", "status": "done",
                          "history": [{"at": T0.isoformat(), "by": "codex", "what": "blocked: parked for Chief"},
                                      {"at": T0.isoformat(), "by": "gemini", "what": "reopened: deciding"}]})
        stop = AssertionError("a closed row must not reach the Chief election or the relay state")
        with mock.patch.object(jobs.chief_relay, "elected_for", side_effect=stop), \
                mock.patch.object(jobs.chief_relay, "acting", side_effect=stop), \
                mock.patch.object(jobs.chief_relay, "current_execution", side_effect=stop), \
                mock.patch.object(jobs.chief_relay, "worker_capabilities", side_effect=stop), \
                mock.patch.object(jobs.chief_relay, "read_json", side_effect=stop):
            for row in d["jobs"]:
                self.assertFalse(jobs.claimable(d, row, {"mini", "any"}, T0, "gemini"), row["status"])
                self.assertFalse(jobs.claimable(d, row, {"mini", "any"}, T0, "gemini", {}), row["status"])
            self.assertIsNone(jobs.choose_next(d, "gemini", {"mini", "any"}, T0))

    def test_one_scan_reads_leases_capabilities_and_the_chief_once(self):
        d = self.chief_rows(*["done"] * 50, "open", "open")
        d["jobs"] += queue(("mini", "cut one", {}), ("mini", "cut two", {}))["jobs"]
        for i, row in enumerate(d["jobs"]):
            row["id"] = f"J{i + 1:04d}"
        acted = ([("gemini", True, "ready")], "gemini")
        with mock.patch.object(jobs.chief_relay, "acting", return_value=acted) as elect, \
                mock.patch.object(jobs.chief_relay, "current_execution", return_value=None) as lease, \
                mock.patch.object(jobs.chief_relay, "worker_capabilities", return_value={}) as caps, \
                mock.patch.object(jobs.chief_relay, "delegated_from", return_value=""), \
                mock.patch.object(jobs.chief_relay, "read_json", side_effect=AssertionError("queue re-read")), \
                mock.patch.object(jobs.workflow, "claimable", return_value=False) as rule:
            self.assertIsNone(jobs.choose_next(d, "gemini", {"mini", "any"}, T0))
        self.assertEqual(rule.call_count, 4)  # the two open Chief rows and the two open cuts; no closed row
        self.assertEqual((elect.call_count, lease.call_count, caps.call_count), (1, 1, 1))
        self.assertIs(elect.call_args.args[2], d)  # the queue in hand, not a re-read
        self.assertEqual([c.args[4] for c in rule.call_args_list[:2]], ["gemini", "gemini"])

    def test_open_and_stalled_claimed_chief_rows_keep_their_eligibility(self):
        d = self.chief_rows("open", "claimed")
        stalled = d["jobs"][1]
        stalled.update(by="codex", since=(T0 - dt.timedelta(hours=9)).isoformat(),
                       eta=(T0 - dt.timedelta(hours=6)).isoformat())
        review = {**queue(("mini", "Review the cut", {"kind": "review"}))["jobs"][0], "id": "J0010",
                  "history": [{"at": T0.isoformat(), "by": "codex", "what": "blocked: parked for Chief: ready"},
                              {"at": T0.isoformat(), "by": "gemini", "what": "reopened: deciding"}]}
        d["jobs"].append(review)
        for elected in (True, False):
            acted = ([("gemini", elected, "")], "gemini" if elected else "codex")
            with mock.patch.object(jobs.chief_relay, "acting", return_value=acted), \
                    mock.patch.object(jobs.chief_relay, "delegated_from", return_value=""), \
                    mock.patch.object(jobs.chief_relay, "current_execution", return_value=None), \
                    mock.patch.object(jobs.chief_relay, "worker_capabilities", return_value={}):
                for row in d["jobs"]:
                    want = jobs.workflow.claimable(row, d["jobs"], T0, "gemini", "gemini" if elected else "",
                                                   {"mini", "any"}, None, {})
                    self.assertEqual(jobs.claimable(d, row, {"mini", "any"}, T0, "gemini"), want, (row["id"], elected))
                    self.assertEqual(jobs.claimable(d, row, {"mini", "any"}, T0, "gemini", {}), want, (row["id"], elected))
                    if elected:
                        self.assertTrue(want, row["id"])  # open, stalled-claimed and reopened review all stay claimable
                    elif jobs.workflow.role_job(row):
                        self.assertFalse(want, row["id"])


if __name__ == "__main__":
    unittest.main()
