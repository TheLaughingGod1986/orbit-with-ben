import json, hashlib
H="/Users/benjaminoats/_desk/J5735/"
sh=lambda s:hashlib.sha256(s.encode()).hexdigest()
fr=json.load(open(H+"evidence/FLOW_READ_2026-12-13T0722Z.json"))
crop={r["row_id"]:r for r in json.load(open(H+"evidence/CROP_RECIPE.json"))["rows"]}
hs={r["row_id"]:r for r in json.load(open(H+"evidence/START_HASHES.json"))}
v02={r["row_id"]:r for r in json.load(open("/Users/benjaminoats/_desk/J5711/ROW_MANIFEST_v02_7e21ac2.json"))["rows"]}
br={r["row_id"]:r for r in json.load(open("/Users/benjaminoats/_desk/J5718/BRIEFS_v01.json"))["rows"]}
pp=json.load(open("/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/PICTURE_PLAN_v03.json"))
cam={}
def walk(o):
    if isinstance(o,dict):
        if o.get("row_id") and "camera" in o: cam[o["row_id"]]=(o["camera"],o.get("prompt",""))
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(pp)
SUF=" any sourced wording is added in edit by J5662."
TAIL=" Continuous natural motion from the supplied start frame. Camera: {c}. Preserve the supplied composition and object identities throughout; no new objects or writing. Keep the hero subjects inside the frame. Continuous slow camera movement, no frozen frames."
ROUTE={"tool":"Flow","mode":"Frames (start frame only, no end frame)","model":"Veo 3.1 - Lite","outputs":"x1","duration_ui":"8s","resolution":"720p","aspect":"16:9","lower_priority":False}
rows=[]
for rid in ["P3:10a","P4:07a","P4:07b","P5:09a"]:
    b=br[rid]["brief"]; assert b.endswith(";"+SUF) or b.endswith(SUF)
    base=b[:-len(SUF)].rstrip(";")+"."
    c,v01=cam[rid]; p=base+TAIL.format(c=c); v=v02[rid]; cr=crop[rid]
    import math
    row={"row_id":rid,
     "start_image":{"accepted_path":hs[rid]["path"],"accepted_sha256":hs[rid]["expected_sha256"],"live_sha256_2026_12_13":hs[rid]["live_sha256"],"hash_match":hs[rid]["match"],"size":hs[rid]["size"],
       "upload_file":{"recipe":"crop box (8,1,1368,766) -> 1360x765 exact 16:9, no resize/pad/stretch","derived_sha256":cr["derived_sha256"],"note":"re-derive from the accepted PNG at commission time and require this exact hash; original untouched"}},
     "v02_source_window":{"timeline_s":v["timeline_s"],"used_window_s":v["used_window_s"],"used_duration_s":v["used_duration_s"],"frames_needed_24fps":v["frames_needed_24fps"],
       "minimum_native_frames_at_24fps":math.ceil(v["frames_needed_24fps"]-1e-9),"native_frames_at_8s_24fps_observed_J5724":192,"coverage":"OK","changed":False,"j2659_window_unchanged":v.get("j2659_window_unchanged")},
     "route":ROUTE,"prompt_proposed":p,"prompt_proposed_sha256":sh(p),
     "prompt_basis":{"start_brief":"~/_desk/J5718/BRIEFS_v01.json (brief that produced the accepted v02 still)","start_brief_sha256":br[rid]["brief_sha256"],
       "template":"J5722 COMMISSION.json prompt template: start brief minus the J5662 edit clause, then continuity/camera lines","v01_camera":c,"v01_video_prompt_sha256":sh(v01),
       "why_not_v01_verbatim":"v01 prompt carries the defects v02 removed (dated/printed papers, unpaid legal bills, calibrated-to-fractions flowmeters)"},
     "clear_air":False,
     "cap":{"takes":1,"displayed_price_credits":5,"row_cap_credits":5,"retake":"none; a failed take returns to Chief"},
     "still_decision":"ACCEPT_START (J5718 STILL_DECISIONS.json, codex)"}
    if rid=="P3:10a": row["v02_source_window"]["coverage_note"]="tightest row: 7.91 s needs 190 frames of the 192 observed on J5724 Lite takes; verify native frame count >= 190 before use, no stretch/freeze if short (returns to Chief)"
    if rid=="P5:09a": row["today_alignment_dependency"]="Final alignment of this shot to the narration's Today passage stays with J5678 (v02 corrections; J5718 REVIEW). Video prep uses the unchanged v02 window 451.80-458.50 [0, 6.70]; if J5678 moves the Today passage, the used window/offset is re-derived from the same take with no stretch, and any shortfall returns to Chief. Not a circular wait."
    rows.append(row)
m={"job":"J5735","film":"HOS:011","status":"PROPOSED execution manifest for elected-Chief commissioning; not spend authority; no video until a separate explicit commission",
 "generated_at":"2026-12-13","ref":"J5718",
 "source_manifest":{"path":"~/_desk/J5711/ROW_MANIFEST_v02_7e21ac2.json","sha256":"fa1d4a7fb9d599071f546526628d8baf2ccbb319f71b578d57e094709e9bc680"},
 "decisions":{"path":"OWB jobs/reviews/J5718/STILL_DECISIONS.json (PR1956, codex/j5718-review, unmerged at prep time)","accepted":[r["row_id"] for r in rows],"excluded_FIX_rows":["P4:08a","P4:09a","P5:07b","P5:15a"]},
 "separate_from":"J5719/J5722 original four (P2:10a, P4:02b, P4:03b, P4:04b; produced by J5724). Not an amendment or expansion of that commission.",
 "fresh_evidence":{"file":"evidence/FLOW_READ_2026-12-13T0722Z.json","read_utc":[fr["read_at_start"],fr["read_at_end"]],"lock":fr["lock"],
   "ultra":fr["entitlement"]["ultra"],"balance_credits":fr["entitlement"]["balance"],"balance_end":fr["balance_end"],
   "pending":fr["shared_ledger_under_lock"]["pending"],"liability":fr["shared_ledger_under_lock"]["liability"],
   "active_reservations":fr["shared_ledger_under_lock"]["active_reservations"],"active_reservation_caps_total":7624,"inactive_reservation_count":fr["shared_ledger_under_lock"]["inactive_reservation_count"],
   "veo_lite_displayed":fr["veo_lite"]["prices"],
   "settings_read":{"models":fr["veo_lite"]["models"],"outputs":fr["veo_lite"]["outputs"],"durations":fr["veo_lite"]["durations"],"aspects":fr["veo_lite"]["aspects"],"selected":fr["veo_lite"]["resolution_read"]["selected"],"pill":fr["veo_lite"]["resolution_read"]["pill"]},
   "create_clicks":0,"reservations_written":0,"ledger_unchanged":fr["shared_ledger_end_unchanged"]},
 "caps":{"per_row_credits":5,"batch_total_credits":20,"takes_per_row":1,"cash_gbp":0,
   "headroom_check":{"balance":10030,"minus_liability":0,"minus_active_reservation_caps":7624,"headroom":2406,"batch_fits":True},
   "all32_ceiling":{"ceiling":350,"note":"candidate ceiling, not authority","prior_allocation":{"J5722_commission":20,"J5724_spent":20,"debits":"10050 -> 10030, reservation HOS011_J5722_FOUR_STARTS released"},
     "remaining_uncommissioned_before_this":330,"this_batch":20,"remaining_after_if_commissioned":310,"remaining_rows_after":24,
     "check":"20 (J5722) + 20 (this) + 310 (other 24 rows v02 caps incl. P4:09a option B) = 350; never over 350"}},
 "execution_guards":["explicit Chief commission naming this manifest sha and a new reservation id first (not HOS011_J5722_FOUR_STARTS)",
   "SharedFlowAccounting().reserve(<id>, cap=20) before the first Create, released/reconciled after all rows settle",
   "per Create, under the writer lock: Ultra true, live balance, pending false, headroom vs all active reservations, model Veo 3.1 - Lite, x1, 8s, 720p, 16:9, Frames, displayed \"Generating will use 5 credits\" exactly; any other price stops the batch",
   "upload file hash must equal derived_sha256 before attaching",
   "one attempt per row, no retries; attempt-without-receipt stops the batch",
   "debit per row exactly 5 (balance after == before - 5) recorded; any other debit stops the batch",
   "outputs versioned to NAS 04_Generated-Clips/<commission job>_lite_starts_v01 with sha256; native frame count read from the file, not assumed",
   "no stretch, loop, freeze or timing shift; used window stays [0, used_duration_s]",
   "independent motion-capable review before any assembly use"],
 "unchanged":"narration, originals, v02 windows, J5668 incomplete, J5669, six opening rows J5663/J5678, J4643/J4644, Ben's watch; J5718 FIX rows held on J5734",
 "rows":rows}
s=json.dumps(m,indent=1,ensure_ascii=False)+"\n"
open(H+"EXECUTION_MANIFEST.json","w").write(s)
print(hashlib.sha256(s.encode()).hexdigest())
for r in rows: print(r["row_id"],r["prompt_basis"]["v01_camera"],r["v02_source_window"]["minimum_native_frames_at_24fps"]); print(r["prompt_proposed"][-260:])
