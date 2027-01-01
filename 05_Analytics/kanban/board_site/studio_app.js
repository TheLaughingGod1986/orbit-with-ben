(function () {
  // Studio app, the board's front page (Ben, 28 Oct 2026 mock-up): Overview, Videos, Review, Agents, Schedule.
  // Reads the same board.json as the AI page (/ai). Its only write is Ben's OK / changes tick on the Review tab, sent
  // to /api/checks (the document the old board page sent: same shape, same key, no confirmation).
  // Data comes through the site's own server (api/data.js, J2532). It reads with the server's token, so this page
  // works when the data's repo is private, and it answers 401 to a viewer who is not signed in. GitHub's public
  // addresses below are only the fallback when that server cannot be reached; they work while the repo is public.
  const DATA_REF = "https://api.github.com/repos/TheLaughingGod1986/orbit-with-ben/git/ref/heads/board-data";
  const SIGN_IN = "This board is private. Open your board link on this device to sign in, then come back to this page.";
  // One read from api/data.js. A 401 means "sign in": it is thrown, so the caller stops instead of trying GitHub.
  async function own(query, cache) {
    let key = ""; try { key = localStorage.getItem("studio-board-key") || ""; } catch (e) { /* private window */ }
    const r = await fetch("/api/data?" + query, { cache, credentials: "same-origin", headers: key ? { "x-board-key": key } : {} });
    if (r.status === 401) throw Object.assign(new Error("sign in"), { signIn: true });
    return r;
  }
  // Our own server first; the old way only if it cannot be reached or says no for another reason.
  const elsewhere = (p, old) => p.then(r => r.ok ? r : old()).catch(e => { if (e && e.signIn) throw e; return old(); });
  const oldRef = () => fetch("/api/ref", { cache: "no-cache" }).then(r => r.ok ? r : fetch(DATA_REF, { cache: "no-cache" }))
    .catch(() => fetch(DATA_REF, { cache: "no-cache" }));
  const refFetch = () => elsewhere(own("f=ref", "no-cache"), oldRef);
  const fullBoardFetch = sha => elsewhere(own("f=board" + (sha ? "&sha=" + sha : ""), sha ? "force-cache" : "no-store"),
    () => fetch(sha ? DATA_AT(sha) : DATA + "?t=" + Date.now(), { cache: sha ? "force-cache" : "no-store" }));
  const boardFetch = sha => window.__boardUpdates ? window.__boardUpdates(sha, own, fullBoardFetch) : fullBoardFetch(sha);
  const DATA_AT = sha => `https://raw.githubusercontent.com/TheLaughingGod1986/orbit-with-ben/${sha}/board.json`;
  const DATA = "https://raw.githubusercontent.com/TheLaughingGod1986/orbit-with-ben/board-data/board.json";
  const TABS = [["overview", "Overview", "⌂"], ["videos", "Videos", "▤"], ["review", "Review", "▶︎"], ["agents", "Agents", "◉"], ["schedule", "Schedule", "▦"], ["topics", "Scores", "◎"]];
  const TOPIC_VIEWS = [["score", "Score"], ["market", "Market"]];
  const QUIET_MIN = 75;  // the relay checks in every 10-20 min; this long without it, the Mac mini is quiet
  const AGENTS = { chief: "Grok", claude: "Claude", codex: "Codex", gemini: "Gemini", cursor: "Cursor", macbook: "MacBook", "macbook-2": "MacBook 2" };
  const POOLS = { elevenlabs: "ElevenLabs", flow: "Flow", vertex: "Vertex", cursor: "Cursor", codex: "Codex" };
  let board = null, lastSha = "", filterCh = "all", filterType = "all", seg = "all", marketNiche = "all", marketFormat = "all", scoreCh = "all", topicsView = "score", scoreView = "upcoming";
  // Videos lane: smart default once per visit unless Ben taps a chip or the hash names a lane (Ben, 7 Nov 2026).
  let videosLaneChosen = false, videosLandingApplied = false;
  const sent = {};  // checkId -> the tick just sent, until board.json shows it
  const MACBOOK = "https://raw.githubusercontent.com/TheLaughingGod1986/orbit-with-ben/macbook-heartbeat/heartbeat.json";
  let macbook = null;  // the MacBook worker's own report (scripts/macbook_worker.py push_heartbeat), every 15 min
  // Ben's oldest board links carry his tick key (/#k=...). The old board page (/board, retired 10 Nov 2026) used to
  // take it; now this page keeps it for the buttons and takes it out of the address bar.
  try {
    const m = location.hash.match(/(?:^#|&)k=([A-Za-z0-9_-]{8,})/);
    if (m) { localStorage.setItem("studio-board-key", m[1]); history.replaceState(null, "", location.pathname + location.search); }
  } catch (e) { /* private window: the cookie still works */ }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  }
  // Channels come from board.channels (channels/*/channel.json via board_publish); these two are the fallback for an
  // older board.json. A third channel shows up here, in the filters and on its tiles with no page change.
  const DEFAULT_CHANNELS = [{ slug: "owb", label: "OWB", name: "Orbit With Ben", short: "Orbit", home: true },
                            { slug: "hos", label: "HOS", name: "History of Science", short: "HOS" }];
  const channelList = () => ((board || {}).channels || []).length ? board.channels : DEFAULT_CHANNELS;
  const homeChannel = () => channelList().find(c => c.home) || channelList()[0];
  const chInfo = label => channelList().find(c => c.label === String(label || "").toUpperCase()) || homeChannel();
  const repoLabel = repo => (channelList().find(c => c.slug === repo) || homeChannel()).label;
  const chName = label => chInfo(label).name;
  const ch = v => chInfo(v.channel).short || chInfo(v.channel).label;
  function watchFormat(v) {
    const w=v.watch||{};
    if(['long','short'].includes(w.type)) return w.type;
    return /(?:^|\/)10_Shorts\/|(?:^|\/)[^/]*_short(?:_v\d+[a-z0-9-]*)?(?:_PHONE)?\.mp4$/i.test(String(w.file||'').replace(/\\/g,'/'))?'short':'';
  }
  function normalizeCut(v) {
    const format=watchFormat(v);
    return format && format!==v.type && !(v.youtube||{}).videoId ? {...v,type:format,cutFormatCorrected:true}:v;
  }
  const kind = v => normalizeCut(v).type === "short" ? "Short" : "Long";
  function unconfirmedCut(v) {
    if ((v.production||{}).scope==='cut' && (v.production||{}).scopeVersion===v.version && (!(v.watch||{}).version || v.watch.version===v.version)) return false;
    return (v.production||{}).scope==='unconfirmed_cut' || !!normalizeCut(v).cutFormatCorrected || !!(v.watch && ((v.production||{}).milestones||[]).some(m=>/^\s*AR cohort:/i.test((m.source||{}).note||m.evidence||'')));
  }
  const relatedProduction=v=>(v.production||{}).projectHistory||v.production||{};
  const relatedStage=v=>currentProduction({...v,production:relatedProduction(v)})[0];
  const detailLink = v => `#v=${encodeURIComponent(v.key)}`;  // every video opens in the hub (Ben, 28 Oct: not the old board)
  const LIVE = j => j && (j.status === "claimed" || j.status === "open" || j.status === "blocked");

  // A real picture only: the YouTube thumbnail when the video has an id, otherwise a channel tile with its number.
  function thumb(v) {
    // YouTube has no thumbnail for a private or scheduled video (404): ask only for public ones.
    const id = isLive(v) && v.youtube.videoId;
    const fallback = `<span class="tile ${esc(chInfo(v.channel).slug)}">${esc(v.number || "")}</span>`;
    return `<div class="thumb">${id ? `<img loading="lazy" alt="" src="https://i.ytimg.com/vi/${esc(id)}/mqdefault.jpg" onerror="this.remove()" onload="if(this.naturalWidth<=120)this.remove()">` : ""}${fallback}</div>`;
  }

  // Step progress the worker reported (never an estimate): the furthest-along live job on the video.
  function progressOf(v) {
    const p = (v.jobs || []).filter(j => j.status === "claimed").map(j => j.progress).filter(p => p && p.of > 0)
      .sort((a, b) => b.step / b.of - a.step / a.of)[0];
    return p ? { step: p.step, of: p.of } : null;
  }
  // Percent of the steps the agent reported done (Ben, 28 Oct: "add percentages"), never an estimate.
  const pct = p => Math.round(Math.min(1, Math.max(0, p.step / p.of)) * 100);
  const bar = (p, left) => p ? `<div class="prog"><div class="bar"><i style="width:${pct(p)}%"></i></div><span><b>${pct(p)}%</b> · ${p.step} of ${p.of}${left ? " · " + left : ""}</span></div>` : "";

  // ETA (Ben, 28 Oct): from when the job started and the steps it reported, else the typical time for that kind of
  // job (board owb estMin, from past runs). Always "about"; a job past its estimate says so instead of inventing one.
  const MIN = 6e4;
  function etaOf(j, now) {
    const full = ((((board || {}).owb || {}).jobs) || []).find(x => x.id === j.id) || {};
    const start = Date.parse(full.claimedAt || j.claimedAt || ""), est = +(full.estMin || j.estMin) || 0;
    if (!start || isNaN(start)) return null;
    const p = j.progress || full.progress || {}, done = +p.step || 0, of = +p.of || 0, spent = Math.max(0, now - start);
    let left = null;
    if (done > 0 && of > done) left = spent / done * (of - done);
    else if (est) left = est * MIN - spent;
    if (left == null) return null;
    if (left <= 0) return { over: true };
    return { min: Math.max(1, Math.round(left / MIN)), at: now + left };
  }
  const etaText = e => !e ? "" : e.over ? "taking longer than usual"
    : `about ${e.min < 60 ? e.min + " min" : Math.round(e.min / 6) / 10 + " h"} left (done ~${new Date(e.at).toLocaleTimeString("en-GB", { timeZone: "Europe/London", hour: "2-digit", minute: "2-digit" })})`;
  const clip = (s, n) => { s = String(s || ""); return s.length > n ? s.slice(0, n - 1) + "…" : s; };
  const activeJob = v => (v.jobs || []).find(j => j.status === "claimed");
  // One meaning of "working" everywhere (Ben, 28 Oct: 11 / 1 / 0 read as a contradiction): an agent has claimed a job
  // on it right now. The tracker's looser v.working flag is not used here.
  const isWorking = v => !!activeJob(v);
  // Production work still open on a film (Ben, 23 Nov 2026: FOH pilot 2 showed "Scheduled" while its rework ran, its
  // progress was invisible, and queued work read as "In progress"). The relay's condition checks and launch-day jobs
  // (Studio reads, listings, thumbnail tests) are not production work.
  const REWORK_KINDS = new Set(["script", "facts", "vo", "image", "chart", "assembly", "video", "qa"]);
  const REWORK_LABEL = { script: "Script", facts: "Fact check", vo: "Voice-over", image: "Archive photos", chart: "Graphics",
    assembly: "Picture and edit", video: "Video clips", qa: "Quality check" };
  const isRecheck = j => /^Verify condition for\b/i.test(String((j && j.title) || ""));
  const reworkJobs = v => (v.jobs || []).filter(j => LIVE(j) && !isRecheck(j) && REWORK_KINDS.has(String(j.kind || "").toLowerCase()));
  const inRework = v => !isLive(v) && reworkJobs(v).length > 0;
  function jobStepText(j) {
    const p = j.progress || {}, step = +p.step || 0, of = +p.of || 0;
    const state = j.status === "claimed" ? `${AGENTS[j.by] || j.by || "an agent"} on it now`
      : j.status === "blocked" ? "waiting for a step" : step ? "paused, waiting for an agent to pick it back up" : "queued, no agent on it yet";
    const plan = Array.isArray(p.plan) ? p.plan : [], next = plan.length === of && step < of ? ` · next: ${plan[step]}` : "";
    return `${REWORK_LABEL[String(j.kind || "").toLowerCase()] || "Work"}${of ? `: step ${step} of ${of}` : ""} · ${state}${next}`;
  }
  // A job's named steps, ticked as they finish (Ben, 23 Nov 2026: "with any job still in progress, I can't see the list
  // of outstanding tasks that are left"). Workers record them with `jobs.py progress --plan "a | b | c"`.
  function planSteps(j) {
    const p = (j && j.progress) || {}, plan = Array.isArray(p.plan) ? p.plan : [];
    if (!plan.length) return "";
    const done = Math.max(0, Math.min(+p.step || 0, plan.length));
    return `<ol class="plan-steps">${plan.map((s, i) => `<li class="${i < done ? "done" : i === done ? "next" : "left"}">${i < done ? "✓" : "○"} ${esc(s)}${i === done ? " <span class=\"meta\">(next)</span>" : ""}</li>`).join("")}</ol>`;
  }
  const reworkLine = v => reworkJobs(v).slice(0, 4).map(j => `<span class="meta step-line">${esc(jobStepText(j))}</span>`).join("");

  // What the agents are doing on a video, in one line: who, the task, and the step they reported.
  function doing(v) {
    const j = activeJob(v);
    if (!j) return "";
    const left = etaText(etaOf(j, Date.now()));
    return `<span class="doing">${esc(AGENTS[j.by] || j.by || "An agent")} · ${esc(clip(j.remaining_action || j.title, 70))}</span>`
      + (progressOf(v) ? bar(progressOf(v), left) : left ? `<span class="meta">${esc(left)}</span>` : "");
  }
  function jobGroups(vs) {
    const groups = new Map();
    for (const v of vs) {
      const j = activeJob(v);
      const id = (j && j.id) || v.key;
      groups.set(id, (groups.get(id) || []).concat([v]));
    }
    return [...groups.values()];
  }
  const alsoOn = rest => !rest.length ? "" : `<span class="meta">Same job also covers ${rest.length} more: ${esc(rest.map(v =>
    `${v.number}${v.type === "short" ? " Short" : ""}`).join(", "))}</span>`;
  // Running jobs no video carries (audits, checks, batch fixes): the same set on Overview and Videos.
  function studioJobs(b) {
    const onVideo = new Set((((b.tracker || {}).videos) || []).filter(isWorking).map(v => activeJob(v).id));
    return (((b.owb || {}).jobs) || []).filter(j => j.status === "claimed" && !onVideo.has(j.id));
  }
  function jobCard(j) {
    const left = etaText(etaOf(j, Date.now())), p = j.progress && j.progress.of ? j.progress : null;
    const working = j && j.status === "claimed";
    const dot = working ? `<span class="p24-working-dot" role="img" aria-label="A job is in progress"></span>` : "";
    return `<a class="row${working ? " is-working" : ""}" href="${jobRoute(j.id)}">${dot}<div class="thumb job" aria-hidden="true">⚙</div><div class="body"><b>${esc(clip(jobPlain(null, j), 110))}</b>
      <span class="meta">Studio job · not one video</span><span class="doing">${esc(AGENTS[j.by] || j.by || "An agent")}</span>
      ${p ? bar(p, left) : left ? `<span class="meta">${esc(left)}</span>` : ""}${planSteps(j)}</div><span class="chev">›</span></a>`;
  }
  const uatLink = v => `#uat=${encodeURIComponent(v.key)}`;

  function pendingChanges(v) {
    if (isLive(v)) return false;
    const local=sent[v.checkId], c=local && local.key===v.key ? local : v.type==='long' ? v.check : null;
    return !!c && c.verdict==='change' && c.handled!==true && !!c.version && c.version===v.version;
  }
  // Passed / Scheduled status in plain words (Ben, 7 Nov 2026). Never invent a publishAt or YouTube id.
  function listingLine(v) {
    const L = v.listing || {}, yt = v.youtube || {};
    if (L.status) return L.status;
    if (yt.state === "scheduled" && (yt.publishAtLondon || yt.publishAt)) {
      const raw = String(yt.publishAtLondon || yt.publishAt).replace(/\s*(GMT|BST|UTC)\s*$/i, "").trim();
      return /London/i.test(raw) ? `Scheduled for ${raw}` : `Scheduled for ${raw} London`;
    }
    if (Array.isArray(L.missing) && L.missing.length) return "Needs " + L.missing.join(", ");
    if (L.complete) return L.destination === "social" ? "Ready to post" : "Ready to upload";
    return "";
  }
  // Scheduled on YouTube with a real publishAt only — never invent a slot (Ben, 7 Nov 2026).
  const isScheduledNotPublic = v => {
    const yt = v.youtube || {};
    return !isLive(v) && yt.state === "scheduled" && !!(yt.publishAt || yt.publishAtLondon);
  };
  // Specialist / Chief review — agent-owned QA, never a Ben blocker (Ben, 7 Nov 2026).
  function isQa(v) {
    if (v.lane === "ready" && v.readyFor && v.readyFor !== "Ben") return true;
    return (v.jobs || []).some(j => {
      // The relay's "Verify condition for ..." checks wait on other work; they are not a review of the film.
      if (!LIVE(j) || isRecheck(j)) return false;
      const kind = String(j.kind || "").toLowerCase();
      if (kind === "review" || kind === "qa" || kind === "chief") return true;
      return !kind && /\b(review|KEEP|shot list|Chief QA|frame review)\b/i.test(j.title || "");
    });
  }
  // Waiting on Ben's watch only (same gate as Review / forBen, without the uniqueVideos pass).
  function needsBenWatch(v) {
    return !isLive(v) && v.lane === "ready" && v.readyFor === "Ben" && !sent[v.checkId] && !pendingChanges(v)
      && !!(v.watch || {}).url;
  }
  // Nine exclusive Videos swim lanes. Later stages win. Only UAT is Ben's; everything else is agent-run
  // (Ben, 7 Nov 2026). UAT OK → Passed; UAT notes/fixes → In progress (pendingChanges / changes).
  const VIDEO_LANE_ORDER = ["backlog", "todo", "progress", "qa", "uat", "passed", "scheduled", "live", "postlive"];
  const VIDEO_LANE_CHIPS = [
    ["backlog", "Backlog"], ["todo", "To do"], ["progress", "In progress"], ["qa", "QA"], ["uat", "UAT"],
    ["passed", "Passed"], ["scheduled", "Scheduled"], ["live", "Live"], ["postlive", "Post-live"],
  ];
  const VIDEO_LANE_COPY = {
    backlog: { title: "Backlog", blurb: "Planned, not started yet." },
    todo: { title: "To do", blurb: "In the work mix · waiting for its next step. Agents own this — nothing for Ben." },
    // Working-now vs waiting: claimed jobs surface first; open/blocked/queued stay in this lane (Ben, 7 Nov 2026).
    progress: { title: "In progress", blurb: "Working now first (green pulse = a claimed job). Waiting and queued cuts stay below. UAT notes land here too — not a Ben blocker." },
    qa: { title: "QA", blurb: "Specialist review · not for Ben." },
    uat: { title: "UAT", blurb: "Ready for your watch. Pass → Passed (ready to schedule). Notes → In progress for the agents." },
    passed: { title: "Passed", blurb: "You passed it · ready to schedule. Agents finish the listing package and upload handoff." },
    scheduled: { title: "Scheduled", blurb: "On YouTube · waiting to go public. Agents own the schedule — nothing for Ben." },
    live: { title: "Live", blurb: "Public." },
    postlive: { title: "Post-live", blurb: "Public · improvements still open (pins, Related, thumb tests). Agents own these." },
  };
  // Same signal Overview uses for the green pulse: a claimed job on this cut (not open/blocked/waiting).
  const videoHasActiveWork = v => isWorking(v);
  function partitionProgressVideos(items) {
    const working = [], waiting = [];
    for (const v of items || []) {
      if (videoHasActiveWork(v)) working.push(v);
      else waiting.push(v);
    }
    return { working, waiting };
  }
  // Parent film key for progress24h lookup (Shorts share the long's film progress; never invent a %).
  function videoFilmKey(v) {
    const key = String((v && v.key) || "");
    const m = /^([A-Z]+:\d{3})/.exec(key);
    return m ? m[1] : key;
  }
  function videoProgressDelta(v, b) {
    const p = b && b.progress24h;
    if (!p) return null;
    const filmKey = videoFilmKey(v);
    if (!filmKey) return null;
    const films = p24MergeFilms(p.films || [], p.moved || []);
    const f = films.find(x => x.film === filmKey || x.film === v.key
      || p24InFocus(v.key, new Set([x.film])) || p24InFocus(filmKey, new Set([x.film])));
    return f ? p24FilmPct(f) : null;
  }
  // Hash params after the tab id: #videos&lane=progress&focus=OWB:034
  function videosHashParams() {
    const raw = (location.hash || "").replace(/^#/, "");
    if (!raw || raw === "videos") return new URLSearchParams();
    if (raw.startsWith("videos")) return new URLSearchParams(raw.slice("videos".length).replace(/^\?/, "").replace(/^&/, ""));
    return new URLSearchParams();
  }
  function videosLaneFromHash() {
    const lane = String(videosHashParams().get("lane") || "").toLowerCase();
    return VIDEO_LANE_ORDER.includes(lane) ? lane : "";
  }
  function videosFocusFromHash() {
    return String(videosHashParams().get("focus") || videosHashParams().get("film") || "").trim();
  }
  function videosJumpHref(filmKey) {
    const key = String(filmKey || "").trim();
    if (!key) return "#videos&lane=progress";
    return `#videos&lane=progress&focus=${encodeURIComponent(key)}`;
  }
  function defaultVideosLane(b) {
    const vs = uniqueVideos((((b || {}).tracker || {}).videos) || []);
    if (vs.some(needsBenWatch)) return "uat";
    return "progress";
  }
  // Apply once when Ben opens Videos with no lane in the hash and has not picked a chip this visit.
  function ensureVideosLanding(b) {
    if (current() !== "videos" || videoKey()) return;
    if (routeView() === "producing") return;
    const hashLane = videosLaneFromHash();
    if (hashLane) {
      seg = hashLane;
      videosLaneChosen = true;
      return;
    }
    if (videosLaneChosen || videosLandingApplied) return;
    const tab = (location.hash || "").replace(/^#/, "").split("&")[0];
    // Bare #videos, empty hash while on Videos, or #videos&… without lane.
    if (tab && tab !== "videos") return;
    seg = defaultVideosLane(b);
    videosLandingApplied = true;
  }
  function videoLane(v) {
    if (v.collapsed && isLive(v)) return null;
    // A retired private copy (video_overrides.json "retired") is not work for anyone (9 Dec 2026).
    if (v.retired) return null;
    if (isLive(v) && (v.jobs || []).some(LIVE)) return "postlive";
    if (isLive(v)) return "live";
    if (needsBenWatch(v)) return "uat";
    // Scheduled or passed with production work still open: it is being reworked, not waiting to go public.
    if ((isScheduledNotPublic(v) || v.lane === "approved") && inRework(v)) return "progress";
    if (isScheduledNotPublic(v)) return "scheduled";
    // Passed stays Passed even while an upload/social job runs — it is ready to schedule, not a Ben hold.
    if (v.lane === "approved") return "passed";
    // Ben's Request changes / notes return the film to In progress before QA.
    if (pendingChanges(v) || v.lane === "changes") return "progress";
    // Claimed work wins over QA: a sibling open/blocked review/QA/Chief must not hide a film
    // that has an agent claimed on it, and a claimed review itself is Working now (Ben, 7 Nov 2026).
    if (isWorking(v)) return "progress";
    if (isQa(v)) return "qa";
    if ((v.jobs || []).some(LIVE)) return "progress";
    if (v.lane === "upcoming") return "backlog";
    if (["progress", "ready", "changes", "approved"].includes(v.lane)) return "todo";
    if (v.lane === "done") return "todo";
    return "todo";
  }
  function stage(v) {
    const lane = videoLane(v);
    if (lane === "live" || isLive(v)) return "Published";
    if (lane === "postlive") return "Post-live improvements";
    if (lane === "progress" && inRework(v) && (isScheduledNotPublic(v) || v.lane === "approved")) {
      const when = isScheduledNotPublic(v) ? listingLine(v).replace(/^Scheduled for /, "") : "";
      return when ? `Being reworked before launch (scheduled ${when})` : "Being reworked before launch";
    }
    if (lane === "scheduled") return listingLine(v) || "Scheduled";
    if (lane === "passed") return listingLine(v) || "Ready to schedule";
    if (lane === "uat") return "Ready for you";
    if (lane === "qa") return "In review";
    if (pendingChanges(v) || v.lane === "changes") return "Fixing your changes";
    if ((v.youtube || {}).state === "scheduled") return listingLine(v) || "Scheduled";
    if (v.lane === "ready") return v.readyFor === "Ben" ? "Ready for you" : `Waiting on ${v.readyFor || "a check"}`;
    if (v.lane === "approved") return listingLine(v) || "Ready to schedule";
    if (v.lane === "done") return v.youtube && v.youtube.state === "scheduled" ? (listingLine(v) || "Scheduled") : "On YouTube";
    const live = (v.jobs || []).find(j => j.status === "claimed");
    if (live) return "Working now";
    if ((v.jobs || []).some(j => j.status === "blocked")) return "Waiting";
    // Open jobs nobody has claimed are queued, not in progress (Ben, 23 Nov 2026).
    if ((v.jobs || []).some(j => j.status === "open")) return "Queued · no agent on it yet";
    return v.lane === "upcoming" ? "Planned" : "In progress";
  }

  // Only with its video attached (Ben, 5 Nov 2026: three Shorts showed at 12:49:43 and their links came 40 s later, so
  // Watch & review opened an empty page).
  const forBen = vs => uniqueVideos(vs).filter(v => !isLive(v) && v.lane === "ready" && v.readyFor === "Ben" && !sent[v.checkId] && !pendingChanges(v)
    && !!(v.watch || {}).url);
  // Approve / Changes show for a long, or a Short with an ask.
  const canTick = v => v.type === "long" || !!v.ask;

  // Ben's tick: the document api/checks.js expects.
  function boardKey() { try { return localStorage.getItem("studio-board-key") || ""; } catch (e) { return ""; } }
  function tickDoc(v, verdict, raw) {
    const fixes = verdict === "ok" ? [] : String(raw || "").split(/\n+/).map(line => {
      const m = line.match(/^\s*(\d{1,2}:\d{2})\s*[:\-]?\s*(.+)$/);
      return m ? { t: m[1], text: m[2].trim() } : { t: "", text: line.trim() };
    }).filter(f => f.text);
    const doc = { film: v.key.split(":S:")[0], version: v.version || "", verdict, fixes, note: verdict === "ok" ? "" : raw, at: new Date().toISOString() };
    if (v.ask) Object.assign(doc, { job: v.ask.job, what: v.ask.what });
    return doc;
  }
  function toast(msg, bad) {
    let t = document.getElementById("toast");
    if (!t) { t = document.createElement("div"); t.id = "toast"; t.setAttribute("role", "status"); document.body.appendChild(t); }
    t.className = bad ? "bad on" : "on"; t.textContent = msg;
    clearTimeout(t._h); t._h = setTimeout(() => { t.className = bad ? "bad" : ""; }, bad ? 6000 : 1800);
  }
  // J5551 (11 Dec 2026): the Home Screen app keeps its own cookies, apart from Safari, so a link opened in Safari
  // doesn't link it. A refused tap opens this box: type the code the link page shows, and this app is linked.
  function asHomeApp() {
    try { return !!(navigator.standalone || (window.matchMedia && matchMedia("(display-mode: standalone)").matches)); } catch (e) { return false; }
  }
  function openLinkBox(j, retry) {
    if (document.getElementById("link-box")) return;
    const app = asHomeApp();
    const bg = document.createElement("div");
    bg.className = "sheet-bg"; bg.id = "link-box";
    const where = app ? "the Home Screen app. It keeps its own sign-in, apart from Safari"
      : `${esc(location.host)} in this browser${j && j.device ? " (" + esc(j.device) + ")" : ""}`;
    bg.innerHTML = `<div class="sheet" role="dialog" aria-label="Link this phone"><h3>Link this phone</h3>
      <p>Not sent: the board is not linked yet in ${where}.</p>
      <p>Open the file <b>Link iPhone to the board</b> in iCloud Drive, tap its link, then type the code it shows here.</p>
      <input id="link-code" autocomplete="one-time-code" autocapitalize="characters" spellcheck="false" maxlength="9" placeholder="ABCD-EFGH"
        style="font:600 24px ui-monospace,Menlo,monospace;letter-spacing:3px;width:100%;box-sizing:border-box;padding:10px;text-transform:uppercase">
      <p id="link-msg" role="status"></p>
      <div class="btns"><button type="button" class="btn" id="link-cancel">Cancel</button><button type="button" class="btn primary" id="link-go">Link this phone</button></div></div>`;
    document.body.appendChild(bg);
    const close = () => bg.remove();
    bg.querySelector("#link-cancel").onclick = close;
    bg.querySelector("#link-go").onclick = async () => {
      const code = bg.querySelector("#link-code").value, msg = bg.querySelector("#link-msg");
      msg.textContent = "Linking…";
      try {
        const r = await fetch("/api/pair", { method: "POST", credentials: "same-origin", headers: { "content-type": "application/json" }, body: JSON.stringify({ code }) });
        const k = await r.json().catch(() => ({}));
        if (!r.ok || !k.ok) { msg.textContent = (k && k.error) || "Didn't work (" + r.status + ")."; return; }
        close(); toast("Linked ✓ Sending again…"); if (retry) retry();
      } catch (e) { msg.textContent = "No connection. Try again."; }
    };
  }
  async function sendTick(v, verdict, raw) {
    const doc = tickDoc(v, verdict, raw), key = boardKey();
    sent[v.checkId] = Object.assign({ key: v.key }, doc);  // Shorts share their long's checkId: mark only this card
    render();
    try {
      const r = await fetch("/api/checks", { method: "POST", credentials: "same-origin",
        headers: Object.assign({ "content-type": "application/json" }, key ? { "x-board-key": key } : {}),
        body: JSON.stringify({ id: v.checkId, doc, app: asHomeApp() ? "webapp" : "browser" }) });
      const j = await r.json().catch(() => ({}));
      if (r.status === 401 && j && j.linked === false) { delete sent[v.checkId]; render(); openLinkBox(j, () => sendTick(v, verdict, raw)); return; }
      if (!r.ok) throw new Error((j && j.error) || "save failed " + r.status);
      if (/^not posted/.test(j.chief || "")) toast("Saved, but it didn't reach the Chief's thread. Tell the Chief in chat too.", true);
      else toast(verdict === "ok" ? "OK sent ✓" : "Changes sent ✓");
    } catch (e) {
      delete sent[v.checkId];
      render();
      toast("Not sent: " + String(e.message || e), true);
    }
  }
  function openChanges(v) {
    const bg = document.createElement("div");
    bg.className = "sheet-bg";
    bg.innerHTML = `<div class="sheet" role="dialog" aria-label="Changes"><h3>Changes for ${esc(v.title)}</h3>
      <p class="meta">One note per line. Start with a time when you can, e.g. 0:38 text doesn't match the voice.</p>
      <textarea id="chg" rows="5" placeholder="0:38 text doesn't match the voice&#10;2:40 shot too dark"></textarea>
      <div class="btns"><button type="button" class="btn" data-x>Cancel</button><button type="button" class="btn primary" data-send>Send changes</button></div></div>`;
    document.body.appendChild(bg);
    bg.querySelector("[data-x]").onclick = () => bg.remove();
    bg.onclick = e => { if (e.target === bg) bg.remove(); };
    bg.querySelector("[data-send]").onclick = () => {
      const raw = bg.querySelector("#chg").value.trim();
      if (!raw) return;
      bg.remove();
      sendTick(v, "change", raw);
    };
    bg.querySelector("#chg").focus();
  }
  // Public on YouTube is published, whatever follow-up jobs it still carries (29 Oct audit: Venus, the Earth and
  // Apophis Shorts sat in "in production" because of a title test or a Related-video step).
  const isLive = v => !!v.youtube && (v.youtube.privacy === "public" || v.youtube.state === "live");
  // Overview "in production": agent lanes only — never UAT / Passed / Scheduled / Live / Post-live (Ben, 7 Nov 2026).
  const inProgress = vs => vs.filter(v => ["todo", "progress", "qa"].includes(videoLane(v)));

  // Publications from now on: YouTube's own schedule first, else the planned air date; one row per YouTube video.
  // A planned air date's time: the channel's own slot on that weekday, else its first slot, else 18:00 (London; the
  // board shows GMT-season dates as written).
  function slotTime(v, chans) {
    const c = (chans || []).find(x => x && (x.label === v.channel || x.slug === v.channel || x.short === v.channel));
    const slots = ((c && c.cadence) || {})[v.type === "short" ? "short" : "long"] || [];
    const wd = v.air ? new Date(v.air + "T12:00:00Z").toLocaleDateString("en-GB", { timeZone: "UTC", weekday: "short" }) : "";
    const hit = slots.find(s => s.startsWith(wd + " ")) || slots[0] || "";
    return /\d\d:\d\d$/.test(hit) ? hit.slice(-5) : "18:00";
  }
  function schedule(vs, now, chans) {
    const seen = new Set(), rows = [];
    for (const v of vs) {
      const yt = v.youtube || {}, at = Date.parse(yt.publishAt || "") || Date.parse(v.air ? `${v.air}T${slotTime(v, chans)}:00Z` : "");
      if (!at || at < now - 36e5 || (yt.state === "live" && yt.privacy === "public")) continue;
      const slot = `${v.channel}|${v.type}|${at}`, id = yt.videoId || "";
      if ((id && seen.has(id)) || seen.has(slot)) {
        const i = rows.findIndex(r => r.slot === slot);  // keep the row that has the YouTube video
        if (i >= 0 && id && !(rows[i].v.youtube || {}).videoId) rows[i] = { v, at, slot, scheduled: yt.state === "scheduled" };
        continue;
      }
      seen.add(slot); if (id) seen.add(id);
      rows.push({ v, at, slot, scheduled: yt.state === "scheduled" });
    }
    return rows.sort((a, b) => a.at - b.at);
  }

  function summary(b, now) {
    const vs = ((b.tracker || {}).videos) || [], m = b.models || {};
    // Every job once: the general list plus the jobs carried on video cards (5 Nov 2026: the Mini's J2176 lives on the
    // 032 card, so "Jobs running" said 1 while the Mini and the MacBook both worked).
    const byId = new Map();
    for (const j of [...(((b.owb || {}).jobs) || []), ...vs.flatMap(v => v.jobs || [])]) if (j && j.id && !byId.has(j.id)) byId.set(j.id, j);
    const jobs = [...byId.values()];
    const quietMin = (now - Date.parse(m.checkedAt || "")) / 6e4;
    const health = !m.checkedAt || isNaN(quietMin) ? ["amber", "No news yet"]
      : quietMin > QUIET_MIN ? ["red", `Mac mini quiet ${Math.round(quietMin / 60)} h`]
      : (m.models || []).some(x => x.status === "red") ? ["amber", "Running, some agents out"] : ["green", "Healthy"];
    const week = scheduledThisWeek(vs, now);
    return {
      health, ready: forBen(vs), working: vs.filter(isWorking),
      progress: inProgress(vs), week, chief: m.chief || {}, runner: m.runner || {},
      jobs: { working: jobs.filter(j => j.status === "claimed").length, queued: jobs.filter(j => j.status === "open").length,
              held: jobs.filter(j => j.status === "blocked").length, doneToday: ((b.owb || {}).day || {}).doneToday || 0 },
    };
  }

  function row(v, extra, href, opts) {
    const working = !!(opts && opts.working);
    const focusKey = videosFocusFromHash();
    const filmKey = videoFilmKey(v);
    const focused = !!(focusKey && (v.key === focusKey || filmKey === focusKey
      || String(v.key || "").startsWith(focusKey + ":") || p24InFocus(v.key, new Set([focusKey]))));
    const dot = working
      ? `<span class="p24-working-dot" role="img" aria-label="A job is in progress on this cut"></span>`
      : "";
    return `<a class="row${working ? " is-working" : ""}${focused ? " is-focus" : ""}" href="${href || detailLink(v)}" data-video-key="${esc(v.key)}" data-film-key="${esc(filmKey)}">${dot}${thumb(v)}<div class="body"><b>${esc(v.title)}</b>
      <span class="meta">${ch(v)} · ${kind(v)}${v.version ? " · " + esc(v.version) : ""}${opts && opts.brief ? "" : " · " + esc(stage(v))}</span>${extra || (isLive(v) ? "" : bar(progressOf(v)))}</div><span class="chev">›</span></a>`;
  }
  // A flag written for the Chief (video_tracker.flags_for, audience "chief") is housekeeping, not something Ben is
  // being asked. The old board hid these; the five-tab app showed them on his Schedule and on a video's page
  // (10 Nov 2026: "Chief: brief text still asks Ben for an OK he already gave" under HOS 007).
  const benFlags = v => (v.flags || []).filter(f => f && f.text && f.audience !== "chief");
  const jobTiles = j => `<div class="seg" aria-label="Job counts"><div><b>${j.working}</b><span>Running</span></div><div><b>${j.queued}</b><span>Queued</span></div><div><b>${j.held}</b><span>Waiting</span></div></div>`;
  const section = (title, n, body, more) => `<section><h2>${esc(title)}${n != null ? ` <span class="n">${n}</span>` : ""}${more || ""}</h2>${body}</section>`;
  const empty = text => `<p class="empty">${esc(text)}</p>`;

  // Milestone progress is independent of job step progress. Older board data stays readable.
  function uatOutlook(v, now) {
    if (pendingChanges(v)) return {label:"Changes requested",detail:"Your notes need correction and fresh QA before another review",tone:"amber"};
    if (v.lane === "ready" && v.readyFor === "Ben") return {label: "Ready for UAT", detail: "Your review can start now", tone: "green"};
    if (["approved", "done"].includes(v.lane)) return {label: "UAT handoff passed", detail: "Follow-up work is shown below", tone: "green"};
    if (unconfirmedCut(v)) return {label:'UAT ETA unavailable',detail:'Progress for this exact cut is unconfirmed',tone:'amber'};
    const p = v.production, e = p && p.eta;
    if (!e) return {label: "UAT ETA unavailable", detail: "Production milestones have not been published yet", tone: "amber"};
    if (e.state === "estimated") {
      const age = (now - Date.parse(p.asOf || "")) / MIN;
      if (!Number.isFinite(age) || age < 0 || age > QUIET_MIN) return {label: "UAT ETA unavailable", detail: "Forecast needs fresh production data", tone: "amber"};
      if (age >= e.upperMinutes) return {label: "UAT ETA unavailable", detail: "Historical range exceeded · waiting for a new production update", tone: "amber"};
      return {label: `UAT in about ${Math.max(0, Math.ceil(e.lowerMinutes - age))}–${Math.ceil(e.upperMinutes - age)} min`,
        detail: `${e.confidence} confidence · historical stage durations · estimate, not a deadline`, tone: "blue"};
    }
    return {label: "UAT ETA unavailable", detail: (e.reasons || []).join(" · ") || "Waiting for production evidence", tone: "amber"};
  }
  const MILESTONES = [['topic','Topic'],['script','Script'],['sources','Fact checks'],['vo','Voice'],['shots','Shot plan'],['picture','Picture'],['edit','Edit'],['thumbs','Packaging'],['qa','Chief QA']];
  const expandedStages = new Map();
  const disclosureState = new Map();
  let renderedView="", renderedNav="";
  let videoSort = 'uat';
  const completeStage = m => ['done','skip','passed'].includes(m.displayState || m.state) && !m.awaitingApproval;
  function milestones(v) {
    const recorded = new Map(((v.production || {}).milestones || []).map(m => [m.id, m]));
    return MILESTONES.map(([id,label]) => Object.assign({id,label,state:'unknown',dependsOn:[]}, recorded.get(id)));
  }
  function progressStats(v) {
    const rows = milestones(v), done = rows.filter(completeStage).length;
    return {rows, done, total:9, percent:Math.round(done / 9 * 100), unknown:rows.filter(m => m.state === 'unknown').length};
  }
  function stageView(m) {
    const state = m.awaitingApproval ? 'review' : m.displayState || m.state;
    if (completeStage(m)) return {text:state === 'skip' ? 'Not required · recorded' : 'Completed',tone:'complete',icon:'✓'};
    if (state === 'review') return {text:'Awaiting approval',tone:'held',icon:'!'};
    if (state === 'blocked' && (m.jobs||[]).some(j=>reviewQueueInfo(board||{},j,Date.now(),macbook))) return {text:'Awaiting review',tone:'held',icon:'!'};
    if (state === 'blocked') return {text:'Waiting',tone:'held',icon:'!'};
    if (['doing','in_progress'].includes(state)) return {text:'In progress',tone:'active',icon:'●'};
    return {text:['todo','pending','queued'].includes(state) ? 'Not started' : 'Unconfirmed',tone:'neutral',icon:'○'};
  }
  function currentProduction(v) {
    const rows = milestones(v), ids = (v.production || {}).activeStages || [];
    const recorded = ids.map(id => rows.find(m => m.id === id)).filter(Boolean).filter(m => !completeStage(m));
    if (recorded.length) return recorded;
    // Backward-compatible selection from explicit stage states, prioritising approval/blocking work.
    const path = (((v.production || {}).eta || {}).criticalPath || []);
    return rows.filter(m => ['held','active'].includes(stageView(m).tone)).sort((a,b) =>
      (stageView(a).tone === 'held' ? 0 : 1) - (stageView(b).tone === 'held' ? 0 : 1)
      || (path.includes(a.id) ? 0 : 1) - (path.includes(b.id) ? 0 : 1));
  }
  const ownerName = m => AGENTS[m.owner] || m.owner || 'Unassigned';
  function conciseEvidence(m) {
    if (m.summary) return m.summary;
    const text = String(m.evidence || ''), parts = [];
    const flow = text.match(/\b(\d+)\s*\/\s*(\d+)\s+Flow\b/i);
    if (m.id === 'picture' && flow && /minted|generated/i.test(text)) parts.push(`${flow[1]}/${flow[2]} Flow shots generated`);
    if (m.version) parts.push(m.version);
    const score = Number((m.source || {}).score);
    if ((m.source || {}).score != null && Number.isFinite(score)) parts.push(`Score ${score}`);
    if (m.id === 'vo' && /Claude\s+(?:QA\s+)?PASS(?:ED)?\b/i.test(text)) parts.push('Claude QA passed');
    return parts.join(' · ');
  }
  function nextAction(m) {
    if (stageView(m).text === 'Awaiting approval') {
      const reviewer = m.reviewer || (/\b(?:parked|awaiting|waiting).*Chief\b/i.test(String(m.evidence || '')) ? 'chief' : '');
      return reviewer === 'chief' ? 'Chief reviews and approves this stage.' : reviewer ? `${AGENTS[reviewer] || reviewer} reviews and approves this stage.` : 'The recorded reviewer needs to approve this stage.';
    }
    const jobs = m.jobs || [];
    const job = jobs.find(j => j.status === 'blocked') || jobs.find(j => j.status === 'claimed') || jobs.find(j => j.status === 'open');
    const raw = m.nextAction || (job || {}).remaining_action || '';
    // Long/internal logs stay intact in technical details; never rewrite them into invented facts.
    if (raw && raw.length <= 140 && !/\bJ\d{3,}|\/[\w.-]+\/|sha256|credits?\b/i.test(raw)) return raw;
    if (stageView(m).tone === 'held') return 'Resolve the recorded blocker before this stage can continue.';
    return job && job.status === 'open' ? 'Waiting for an agent to start; queue timing is unconfirmed.' : 'No next action is recorded. Chief needs to confirm the handoff and owner.';
  }
  function blockerJobs(v,m) {
    const own=new Set((m.jobs||[]).map(j=>j.id)), jobs=new Map();
    for(const j of [...(v.jobs||[]),...(m.jobs||[])]) if(j.id && !jobs.has(j.id)) jobs.set(j.id,j);
    const refs=String((m.source||{}).ref||m.evidence||'').match(/\b[a-f0-9]{7,40}\b/gi)||[];
    return [...jobs.values()].filter(j=>j.status==='blocked').map(j=>{
      const exact=own.has(j.id)||j.stage===m.id;
      const text=[(j.hold||{}).condition,j.result,(j.progress||{}).note].join(' ');
      const reference=refs.some(ref=>new RegExp('\\b'+ref+'\\b','i').test(text));
      return {job:j,scope:exact?'stage':reference?'reference':'video',rank:exact?0:reference?1:2};
    }).sort((a,b)=>a.rank-b.rank || (Date.parse((b.job.hold||{}).checked_at)||0)-(Date.parse((a.job.hold||{}).checked_at)||0) || a.job.id.localeCompare(b.job.id));
  }
  function blockerReason(raw) {
    const text=String(raw||'').replace(/\s+/g,' ').trim();
    if(!text) return '';
    // A narrow source-backed paraphrase for the actual ISS hold; no generated plan or approval inference.
    if(/(?:lacks|missing)[\s\S]{0,80}approved ISS|approved ISS[\s\S]{0,240}remains missing/i.test(text)) return 'Approved moving footage of the International Space Station (ISS) is missing.';
    const sentences=text.split(/(?<=[.!?])\s+/);
    const relevant=sentences.find(x=>/missing|await|blocked|require|need|waiting|reject/i.test(x) && !/^J\d+ verified/i.test(x));
    return clip(relevant||text,240);
  }
  function blockerAction(raw) {
    return clip(String(raw||'').replace(/\bIdentify approved moving ISS opening input, then correct and review AR cohort\b/i,
      'Find an approved moving ISS opening clip, then correct and review the affected cuts'),280);
  }
  function blockerModel(v,m) {
    const entries=blockerJobs(v,m), best=entries[0];
    const source=m.source||{}, reviewer=m.reviewer && (AGENTS[m.reviewer]||m.reviewer);
    const stageApproval=stageView(m).text==='Awaiting approval';
    // A known stage approval must not be explained using an unrelated video-level hold.
    const useJob=best && (best.scope!=='video' || !stageApproval);
    if(useJob) {
      const j=best.job, hold=j.hold||{};
      return {job:j,scope:best.scope,why:blockerReason(hold.reason||hold.condition||j.result)||'The job is waiting, but its reason has not been recorded.',
        action:blockerAction(hold.action||j.remaining_action||'')||(stageApproval?nextAction(m):'No unblock action is recorded. The job owner needs to add the missing next step.'),
        owner:AGENTS[hold.owner||j.by]||hold.owner||j.by||'Not recorded',checkAt:hold.check_at||'',checkedAt:hold.checked_at||'',dependency:j.after||'',others:entries.filter(x=>x.job.id!==j.id)};
    }
    const evidence=String(source.note||source.proof||m.evidence||'');
    const meaningful=evidence.length>10 && /\s/.test(evidence) && !/^[a-f0-9]+$/i.test(evidence);
    return {scope:'stage',why:stageApproval?`Awaiting ${reviewer||'the recorded reviewer’s'} approval.`:meaningful?blockerReason(evidence):`${m.label} is marked waiting, but no stage-specific reason is recorded.`,
      action:stageApproval?nextAction(m):m.nextAction||'No unblock action is recorded. A responsible owner and a specific next step need to be recorded.',
      owner:stageApproval?(reviewer||'Not recorded'):ownerName(m)==='Unassigned'?'Not recorded':ownerName(m),others:entries};
  }
  function reviewQueueInfo(b,j,now,mb=null) {
    if(!j) return null;
    const jobs=((b.owb||{}).jobs)||[], state=(b.workflow||{}).states||{};
    const task=jobs.find(x=>x.kind==='review'&&x.ref===j.id&&['open','claimed'].includes(x.status))||jobs.find(x=>x.recheck_of===j.id&&['open','claimed'].includes(x.status));
    const needsReview=task&&task.kind==='review'&&task.ref===j.id||/(?:parked|awaiting|waiting) for (?:the )?Chief.*(?:review|approval)/i.test(String((j.hold||{}).condition||j.result||''));
    if(!task||!needsReview) return null;
    const fresh=stamp=>{const age=now-Date.parse(stamp||'');return Number.isFinite(age)&&age>=0&&age<=5*MIN;};
    const models=b.models||{}, chief=task.kind==='review'?(task.by||task.for):(models.chief||{}).agent, reviewer=AGENTS[chief]||chief||'Elected Chief';
    const ownState=state[task.id]||{}, predecessor=((b.owb||{}).jobStates||{})[task.after]||{};
    const ready=fresh((b.workflow||{}).at)?['queued','review'].includes(ownState.state):task.status==='open'&&!task.hold&&(!task.after||predecessor.status==='done')&&(!task.notBefore||Date.parse(task.notBefore)<=now);
    const active=jobs.find(x=>x.status==='claimed'&&x.by===chief);
    const next=(b.workflow||{}).next||{}, runner=models.runner||{};
    const starting=runner.state==='working'&&fresh(runner.at)&&next.id===runner.job&&next.worker===chief?jobs.find(x=>x.id===runner.job):null;
    const busy=fresh(models.checkedAt)?active||starting:null;
    const miniBusy=fresh(models.checkedAt)?jobs.find(x=>x.status==='claimed'&&x.needs!=='macbook'&&(state[x.id]||{}).state==='running'):null;
    const estimate=busy&&recordedTaskProgress(busy), started=busy&&Date.parse(busy.claimedAt||'');
    const eta=estimate&&estimate.step>0&&estimate.step<estimate.of&&Number.isFinite(started)&&started<=now?etaOf(busy,now):null;
    const availability=eta&&!eta.over?`Current task estimate: about ${durationText(eta.min)} remaining. A review start time is not reserved.`:'No reliable reviewer-free time is recorded.';
    const mbAge=mb?now-Date.parse(mb.at||''):NaN;
    const macbookText=Number.isFinite(mbAge)&&mbAge>=0&&mbAge<=20*MIN?`MacBook worker: ${mb.state||'state unreported'}${mb.job?' on '+mb.job:''}${(mb.why||[]).length?' · '+mb.why.join('; '):''}.`:'MacBook availability report is stale or missing.';
    return {task,reviewer,ready,busy,miniBusy,availability,macbookText};
  }
  function blockerGuide(v,m,now=Date.now()) {
    const model=blockerModel(v,m), j=model.job, review=reviewQueueInfo(board||{},j,now,macbook);
    const due=Date.parse(model.checkAt||''), checked=Date.parse(model.checkedAt||'');
    const states=((board||{}).owb||{}).jobStates||{}, dependency=states[model.dependency]||{};
    const dependencyStatus={done:'Completed',blocked:'Waiting',claimed:'In progress',open:'Queued',cancelled:'Cancelled'}[dependency.status]||'Status unreported';
    const check=Number.isFinite(due)?`${due<now?'Check overdue: ':'Next recorded check: '}${recordedTime(model.checkAt)}`:'No next check recorded';
    return `<div class="blocker-guide" data-blocker-scope="${model.scope}"><p class="blocker-scope">${model.scope==='reference'?'Related recorded hold':model.scope==='video'?'Video-level hold · stage link unconfirmed':'Recorded stage hold'}</p>
      <h3>${review?(review.task.kind==='review'?'Awaiting specialist review':'Awaiting Chief review'):'What it is waiting for'}</h3><p class="blocker-reason">${esc(model.why)}</p>
      <h3>What moves it on</h3><p class="blocker-action">${esc(model.action)}</p>
      <dl class="blocker-facts"><div><dt>${j?(review?'Previous worker':'Recorded job owner'):'Reviewer / owner'}</dt><dd>${esc(model.owner)}</dd></div><div><dt>Follow-up</dt><dd>${esc(check)}</dd></div>${Number.isFinite(checked)?`<div><dt>Last checked</dt><dd>${esc(recordedTime(model.checkedAt))}</dd></div>`:''}${model.dependency?`<div><dt>Recorded dependency</dt><dd>${esc(model.dependency)} · ${esc(dependencyStatus)}</dd></div>`:''}</dl>
      ${review?`<div class="review-handoff"><p><b>${esc(review.reviewer)} · ${review.ready?'review queued and eligible now':review.task.status==='claimed'?'review job claimed':'review queue state needs confirmation'}</b></p><a class="blocker-job-link" href="${jobRoute(review.task.id)}">Open review job ${esc(review.task.id)} →</a>${review.busy?`<p>${esc(review.reviewer)} is ${review.busy.status==='claimed'?'working on':'starting'} ${esc(review.busy.id)}: ${esc(clip(review.busy.remaining_action||review.busy.title,140))}</p>`:''}${!review.busy&&review.miniBusy?`<p>Mini execution: ${esc(AGENTS[review.miniBusy.by]||review.miniBusy.by||'Worker')} on ${esc(review.miniBusy.id)} · ${esc(clip(review.miniBusy.remaining_action||review.miniBusy.title,140))}. An extra execution slot is not confirmed by this report.</p>`:''}<details class="technical"><summary>Reviewer availability and MacBook</summary><p>${esc(review.availability)}</p><p>${esc(review.macbookText)}</p><p>Device availability does not establish media-review capability or Chief approval authority.</p></details></div>`:''}
      ${Number.isFinite(due)?`<p class="blocker-caption">${review?'The follow-up time does not schedule or delay the queued review.':'The check time is a follow-up, not a promise that the video will move on by then.'}</p>`:''}
      ${j?`<a class="blocker-job-link" href="${jobRoute(j.id)}">Open blocking job ${esc(j.id)} <span aria-hidden="true">›</span></a><details class="technical" data-disclosure="${esc(v.key)}-${esc(m.id)}-hold"><summary>Full recorded blocker</summary><div class="technical-body">${(j.hold||{}).condition?`<p>${esc(j.hold.condition)}</p>`:''}${j.remaining_action?`<p>Recorded next action: ${esc(j.remaining_action)}</p>`:''}${j.result?`<p>${esc(j.result)}</p>`:''}</div></details>`:''}
      ${model.others.length?`<details class="technical" data-disclosure="${esc(v.key)}-${esc(m.id)}-other-holds"><summary>${model.others.length} other recorded video hold${model.others.length===1?'':'s'}</summary><div class="technical-body">${model.others.map(({job})=>`<article><b>${esc(job.title||job.id)}</b><p>${esc(blockerReason((job.hold||{}).condition||job.result)||'Reason not recorded')}</p><p>Next step: ${esc(job.remaining_action||'Not recorded')}</p><a class="blocker-job-link" href="${jobRoute(job.id)}">Open ${esc(job.id)}</a></article>`).join('')}</div></details>`:''}</div>`;
  }
  function durationText(minutes) {
    minutes = Math.max(0, Math.round(minutes));
    const days = Math.floor(minutes/1440), hours = Math.floor(minutes%1440/60), mins = minutes%60;
    return [days ? `${days}d` : '', hours ? `${hours}h` : '', !days && mins ? `${mins}m` : ''].filter(Boolean).join(' ') || 'under 1m';
  }
  function forecastView(v, now) {
    const p = v.production || {}, e = p.eta || {}, o = uatOutlook(v, now);
    if (pendingChanges(v)) return {value:'Pending',reason:'Your requested changes need correction and fresh QA',confidence:'Unavailable',credible:false};
    if (v.lane === 'ready' && v.readyFor === 'Ben') return {value:'Ready now',reason:'Your review can start',confidence:'Ready',credible:false};
    if (['approved','done'].includes(v.lane) || isLive(v)) return {value:'Handoff complete',reason:'Production countdown ended',confidence:'Complete',credible:false};
    if (unconfirmedCut(v)) return {value:'Unconfirmed',reason:'Related project milestones do not establish readiness for this exact cut',confidence:'Unavailable',credible:false};
    if (e.state === 'estimated' && o.tone === 'blue') {
      const age = (now-Date.parse(p.asOf))/MIN;
      return {value:`~${durationText(e.lowerMinutes-age)}–${durationText(e.upperMinutes-age)}`,reason:'Estimated calendar time to your review',confidence:`${e.confidence === 'medium' ? 'Medium' : e.confidence === 'high' ? 'High' : 'Low'} confidence`,credible:true,minutes:e.upperMinutes-age};
    }
    const reasons = (e.reasons || []).join(' ');
    const reason = /fresh production|range exceeded/.test(o.detail) ? o.detail : /manual Flow/.test(reasons) ? 'Manual production timing is unconfirmed'
      : /blocked|review timing|dependency|Requested changes/.test(reasons) ? 'A production dependency needs resolving'
      : /queue|worker/.test(reasons) ? 'Queue start or agent availability is unconfirmed' : 'Insufficient historical timing data';
    const held=currentProduction(v).find(m=>stageView(m).tone==='held');
    const hold=held?blockerModel(v,held):null;
    return {value:'Pending',reason:hold?(hold.scope==='video'?'Video-level hold (stage link unconfirmed): ':'')+hold.why:reason,confidence:'Unavailable',credible:false};
  }
  function milestoneProgress(v) {
    if (isLive(v)) return '<span class="meta">Published</span>';
    if (forBen([v]).length) return '<span class="meta">Finished cut awaiting your review</span>';
    if (v.lane==='changes'||pendingChanges(v)) return '<span class="meta">Changes requested · revision progress not recorded</span>';
    if (['approved','done'].includes(v.lane)) return '<span class="meta">UAT handoff complete</span>';
    if ((v.youtube||{}).state==='scheduled') return '<span class="meta">Scheduled · milestone history retained</span>';
    if (unconfirmedCut(v)) return '<span class="meta">Cut progress unconfirmed · related project work tracked separately</span>';
    const p = progressStats(v);
    return `<div class="milestone-mini" aria-label="${p.percent}% milestone completion; ${p.done} of 9 complete"><div class="track"><i style="width:${p.percent}%"></i></div><span>${p.percent}% <span class="muted">· ${p.done} of 9 milestones complete</span></span></div>`;
  }
  function recordedTime(value) {
    const at=Date.parse(value || '');
    return Number.isFinite(at) ? new Date(at).toLocaleString('en-GB',{timeZone:'Europe/London',day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}) + ' London' : String(value || '');
  }
  function technicalFields(value) {
    if (value == null || value === '') return '';
    if (typeof value !== 'object') return `<span>${esc(value)}</span>`;
    return `<dl class="tech-fields">${Object.entries(value).filter(([,x]) => x != null && x !== '').map(([key,x]) => `<div><dt>${esc(key)}</dt><dd>${technicalFields(x)}</dd></div>`).join('')}</dl>`;
  }
  function stageExplanation(v,m) {
    const rows=milestones(v), own=new Set((m.jobs||[]).map(j=>j.id));
    const linked=[...(v.jobs||[]),...(m.jobs||[])].filter((j,i,all)=>j.id&&all.findIndex(x=>x.id===j.id)===i&&(own.has(j.id)||j.stage===m.id));
    const live=linked.filter(j=>['claimed','open','blocked'].includes(j.status));
    const job=live.find(j=>j.status==='claimed')||live.find(j=>j.status==='blocked')||live[0];
    const missing=(m.displayState||m.state||'unknown')==='unknown'&&!m.awaitingApproval;
    const deps=(m.dependsOn||[]).map(id=>rows.find(x=>x.id===id)).filter(Boolean);
    const unfinished=deps.filter(x=>!completeStage(x)), confirmed=unfinished.filter(x=>stageView(x).text!=='Unconfirmed');
    const scheduled=(v.youtube||{}).state==='scheduled', published=isLive(v);
    let why,action,owner;
    if(job) {
      const state=(((board||{}).workflow||{}).states||{})[job.id]||{};
      const prerequisite=((((board||{}).owb||{}).jobStates||{})[job.after]||{}).status||'state not recorded';
      why=job.status==='claimed'?'A linked job is claimed; recorded activity is available below.':state.reason||(job.hold||{}).condition|| (job.after?`Linked prerequisite ${job.after}: ${prerequisite}. This job has not been claimed.`:'A linked job is queued; its start time is not recorded.');
      action=job.remaining_action||job.title||'Check the linked job for the next recorded action.';
      owner=job.by ? (AGENTS[job.by]||job.by) : 'The linked job has not been claimed.';
    } else if(missing&&(scheduled||published)) {
      why=scheduled?`This video is already scheduled${v.youtube.publishAtLondon?' for '+v.youtube.publishAtLondon:''}. Its ${m.label} decision is missing from the milestone records.`:`This video is already on YouTube. Its historical ${m.label} decision is missing from the milestone records.`;
      action='Reconcile the approval record for this version; this missing record alone is not a reason to restart production.';
      owner=m.id==='qa'?'Chief owns QA decisions; no stage-specific review job is recorded.':'No stage-specific job is recorded.';
    } else if(confirmed.length) {
      why='Recorded prerequisites are unfinished: '+confirmed.map(x=>`${x.label} (${stageView(x).text})`).join(', ')+'.';
      action='Complete or resolve those prerequisites, then record the handoff to this stage.';
      owner='No stage-specific job is recorded; Chief needs to confirm the next owner.';
    } else if(unfinished.length) {
      why='Prerequisite records need confirmation: '+unfinished.map(x=>x.label).join(', ')+'. No linked job establishes whether this stage is waiting or underway.';
      action='Chief needs to reconcile the prerequisite evidence and record the next action and owner.';
      owner='No stage-specific job is recorded.';
    } else {
      why=`${m.label} has no recorded ${m.id==='qa'?'review decision':'stage update'} or linked active job. The records do not establish why it has not moved.`;
      action=m.id==='qa'?'Chief needs to verify whether this version has already passed QA; otherwise queue its review with an eligible reviewer.':'Chief needs to confirm the stage state and queue the next action with an owner.';
      owner=m.id==='qa'?'Chief owns QA decisions; an individual reviewer has not been recorded.':'No stage-specific job is recorded.';
    }
    if(!job&&m.owner) owner='Recorded stage owner: '+(AGENTS[m.owner]||m.owner)+'. No stage-specific active job is recorded.';
    return {missing,why,action,owner,job};
  }
  function stageExplanationHtml(v,m) {
    const c=stageExplanation(v,m);
    return `<div class="next-action stage-explanation"><span>What is happening</span><p>${esc(c.why)}</p><span>Next action</span><p>${esc(c.action)}</p><span>Responsibility</span><p>${esc(c.owner)}</p>${c.job?`<a class="other-stage" href="${jobRoute(c.job.id)}">Open job ${esc(c.job.id)} →</a>`:''}</div>`;
  }
  function milestoneCard(v, m, current) {
    const state = stageView(m), context=stageExplanation(v,m), displayStatus=context.missing?(m.id==='qa'?'QA decision not recorded':'Stage update not recorded'):state.text, saved = expandedStages.get(v.key), open = saved ? saved.has(m.id) : m.id === current;
    const jobs = m.jobs || [], source = m.source || {};
    const times = [['Started',recordedTime(source.startedAt || source.since)],['Completed',recordedTime(source.completedAt)],['Duration',source.durationSeconds ? durationText(source.durationSeconds/60) : '']].filter(([,value])=>value);
    return `<details class="milestone-card ${state.tone}" data-stage="${esc(m.id)}" data-video="${esc(v.key)}" ${open?'open':''}>
      <summary aria-label="${esc(m.label)}: ${esc(displayStatus)}"><span class="stage-icon" aria-hidden="true">${state.icon}</span><span class="stage-copy"><b>${esc(m.label)}</b><small>${esc([displayStatus,conciseEvidence(m)].filter(Boolean).join(' · '))}</small></span><span class="expand-icon" aria-hidden="true">⌄</span></summary>
      <div class="stage-expanded"><dl class="stage-facts"><div><dt>Status</dt><dd>${esc(displayStatus)}</dd></div>${m.owner?`<div><dt>Assigned agent</dt><dd>${esc(ownerName(m))}</dd></div>`:''}${times.map(([label,value])=>`<div><dt>${label}</dt><dd>${esc(value)}</dd></div>`).join('')}</dl>
      ${!completeStage(m)?(state.tone==='held' && !isLive(v)?blockerGuide(v,m):stageExplanationHtml(v,m)):''}
      <details class="technical" data-disclosure="${esc(v.key)}-${esc(m.id)}-tech"><summary>View technical details</summary><div class="technical-body">${m.evidence?`<p>${esc(m.evidence)}</p>`:''}${technicalFields(source)}${jobs.map(j=>technicalFields(j)).join('')}${m.sampleCount!=null?`<p>${esc(m.sampleCount)} comparable historical stage samples</p>`:''}</div></details></div></details>`;
  }
  function currentStageCard(v) {
    if (['approved','done'].includes(v.lane) || isLive(v) || forBen([v]).length) return '';
    const stages = currentProduction(v), m = stages[0];
    if (!m) return `<section class="current-stage"><p class="eyebrow">Current stage</p><h2>No current-stage handoff recorded</h2><p class="muted">The records do not identify an active stage. Chief needs to reconcile the production evidence and record the next job and owner.</p></section>`;
    const state = stageView(m);
    return `<section class="current-stage ${state.tone}"><p class="eyebrow">Current stage</p><h2>${esc(m.label)}${m.id==='picture'?' production':''}</h2>${conciseEvidence(m)?`<p>${esc(conciseEvidence(m))}</p>`:''}
      <p class="stage-status"><span class="status-dot ${state.tone}"></span>${esc(state.text)}</p>${state.tone==='held'?`<button type="button" class="stage-more" data-open-stage="${esc(m.id)}" aria-label="More information about ${esc(m.label)}: ${esc(state.text)}">More information <span aria-hidden="true">↓</span></button>`:`<p class="next-action"><span>Next action</span>${esc(nextAction(m))}</p>${m.owner?`<p class="muted">Assigned agent: <strong>${esc(ownerName(m))}</strong></p>`:'<p class="muted">Chief needs to record the next owner.</p>'}`}
      ${stages.length>1?`<details class="other-stages" data-disclosure="${esc(v.key)}-other"><summary>${stages.length-1} other active stage${stages.length>2?'s':''}</summary>${stages.slice(1).map(x=>`<a class="other-stage" href="#stage-${esc(x.id)}">${esc(x.label)} · ${esc(stageView(x).text)}</a>`).join('')}</details>`:''}</section>`;
  }
  function productionDetail(v, now) {
    const published=isLive(v), changes=!published&&(v.lane==='changes'||pendingChanges(v)), ready=!changes&&forBen([v]).length>0;
    const scheduled=(v.youtube||{}).state==='scheduled', approved=['approved','done'].includes(v.lane);
    if(published||changes||ready||scheduled||approved) {
      const title=published?'Published on YouTube':changes?'Changes requested':ready?'Ready for your review':scheduled?'Scheduled on YouTube':'UAT handoff complete';
      const explanation=published?'This video is published. Production progress and UAT forecasts no longer apply.':changes?'Your requested changes need correction and fresh QA before another review. The earlier milestone records do not measure progress on these revisions.':ready?'A finished cut has been handed over for your review. Incomplete historical milestone records do not describe how much of this cut remains to be made.':scheduled?'This video is scheduled. The publication date is separate from production milestone history.':'Your UAT handoff is complete. Delivery and any linked follow-up work are separate from historical milestone coverage.';
      const linked=[...new Map((v.jobs||[]).filter(LIVE).map(j=>[j.id,j])).values()];
      return section(title,null,`<p class="muted">${esc(explanation)}</p>${changes?'<p class="muted">Your timestamped notes are listed below. The records must identify the correction owner and next action.</p>':''}
        ${linked.length?`<div class="next-action"><span>${published?'Post-publication work':'Linked outstanding work'} · ${linked.length} job${linked.length===1?'':'s'}</span><p>${published?'These linked jobs do not make the published video unfinished. A shared job may also cover other videos.':'Job completion and recorded milestone history are separate from your review decision.'}</p>${linked.map(j=>`<a class="other-stage blocker-job-link" href="${jobRoute(j.id)}">${esc(clip(jobPlain(board,j),160))} · ${esc((JOB_WORD[j.status]||['',j.status])[1])}</a>`).join('')}</div>`:''}
        <details class="technical" data-disclosure="${esc(v.key)}-history"><summary>${unconfirmedCut(v)?'Related project history':'Recorded production history'}</summary><p class="muted">Unconfirmed milestones mean historical records are missing, not that the delivered video is unfinished. Source records and approval requirements remain unchanged.</p>${milestones({...v,production:relatedProduction(v)}).map(m=>milestoneCard(v,m,null)).join('')}</details>`);
    }

    if(unconfirmedCut(v)) {
      const history=relatedProduction(v), rows=milestones({...v,production:history}), m=relatedStage(v), count=rows.filter(completeStage).length;
      const action=m?blockerModel(v,m):null;
      return section('Progress for this cut unconfirmed',null,`<p class="muted">The recorded watch cut${v.version?` (${esc(v.version)})`:''} and the related production work share a project record. Its milestone count does not measure completion of this exact cut. UAT readiness has not been confirmed.</p>
        ${m?`<div class="next-action"><span>Related production work · ${esc(m.label)}</span><p>${esc(stageView(m).text)}</p><p>${esc(action.action)}</p></div>`:''}
        <details class="technical" data-disclosure="${esc(v.key)}-project-history"><summary>Related project history · ${count} of 9 recorded milestones</summary><p class="muted">These are project records, not a cut-specific progress percentage. Original states, approvals and evidence are retained.</p>${rows.map(x=>milestoneCard(v,x,null)).join('')}</details>`);
    }
    const p=progressStats(v), f=forecastView(v,now), production=v.production || {}, e=production.eta || {}, current=(currentProduction(v)[0] || {}).id;
    const fresh = Number.isFinite(Date.parse(production.asOf)) && now-Date.parse(production.asOf)>=0 && now-Date.parse(production.asOf)<=QUIET_MIN*MIN;
    const partial = fresh && !['approved','done','ready'].includes(v.lane) ? (production.partialEstimates || []).filter(x=>x.upperMinutes>(now-Date.parse(production.asOf))/MIN) : [];
    return `<section class="progress-hero" aria-label="Production progress and UAT forecast"><div class="progress-head"><p class="eyebrow">Production progress</p><strong class="progress-number">${p.percent}<span>%</span></strong></div><p class="milestone-caption">${p.done} of 9 milestones complete</p><div class="hero-track" role="progressbar" aria-label="Milestone completion, not production time" aria-valuemin="0" aria-valuemax="9" aria-valuenow="${p.done}"><i style="width:${p.percent}%"></i></div>
      <p class="muted progress-note">Milestone completion · not time elapsed${p.unknown?` · ${p.unknown} unconfirmed`:''}</p><div class="forecast-block"><div><span class="eyebrow">Estimated UAT</span><b>${esc(f.value)}</b></div><span class="confidence">${esc(f.confidence)}</span></div><p class="muted">${esc(f.reason)}</p>
      ${partial.length?`<p class="partial-estimate">Stage estimate only: ${esc(partial[0].label)} · ~${durationText(Math.max(0,partial[0].lowerMinutes-(now-Date.parse(production.asOf))/MIN))}–${durationText(partial[0].upperMinutes-(now-Date.parse(production.asOf))/MIN)} remaining · low confidence. Full UAT estimate unavailable.</p>`:''}
      <details class="technical forecast-diagnostics" data-disclosure="${esc(v.key)}-forecast"><summary>How this estimate works</summary><div class="technical-body"><p>${esc(e.basedOn || 'Timing needs comparable completed stages and confirmed dependencies. Task completion does not imply video readiness.')}</p>${e.reasons && e.reasons.length?`<ul>${e.reasons.map(r=>`<li>${esc(r)}</li>`).join('')}</ul>`:''}${e.criticalPath && e.criticalPath.length?`<p>Critical path: ${esc(e.criticalPath.join(' → '))}</p>`:''}<p>Updated: ${esc(production.asOf || 'Not published')}. Publication dates and your watch time are separate from UAT readiness. Confidence is qualitative, not a calibrated probability.</p></div></details></section>
      ${currentStageCard(v)}<section class="milestone-timeline"><h2>Production milestones <span class="n">${p.done}/9</span></h2><div class="stage-strip" aria-hidden="true">${p.rows.map(m=>`<i class="${stageView(m).tone}"></i>`).join('')}</div>${p.rows.map(m=>`<div id="stage-${m.id}">${milestoneCard(v,m,current)}</div>`).join('')}</section>`;
  }
  function videoUpdated(v) {
    const dates=[v.updatedAt,(v.check||{}).at,...milestones(v).flatMap(m=>{const s=m.source||{};return [s.updatedAt,s.completedAt,s.startedAt,s.since,...(m.jobs||[]).map(j=>(j.progress||{}).at)]})];
    // production.asOf is the publisher clock, not a meaningful production update.
    return Math.max(0,...dates.map(d=>Date.parse(d||'')).filter(Number.isFinite));
  }
  const blockedVideo=v=>currentProduction(v).some(m=>stageView(m).tone==='held') || (v.jobs||[]).some(j=>j.status==='blocked');
  function sortVideos(vs, mode, now) {
    return vs.slice().sort((a,b)=>{
      if(mode==='updated') return videoUpdated(b)-videoUpdated(a);
      if(mode==='blocked') return Number(blockedVideo(b))-Number(blockedVideo(a));
      if(mode==='stage') {const ai=MILESTONES.findIndex(([id])=>id===(currentProduction(a)[0]||{}).id),bi=MILESTONES.findIndex(([id])=>id===(currentProduction(b)[0]||{}).id);return (ai<0?99:ai)-(bi<0?99:bi);}
      const af=forecastView(a,now),bf=forecastView(b,now);
      return Number(bf.credible)-Number(af.credible) || (af.credible && bf.credible ? af.minutes-bf.minutes : 0);
    });
  }
  function videoProductionRow(v, now, b) {
    if (isLive(v)) return row(v, "");
    const historyOnly=!inRework(v) && (forBen([v]).length || pendingChanges(v) || ['approved','done','changes'].includes(v.lane) || (v.youtube||{}).state==='scheduled');
    // A passed or scheduled film back in production: its recorded milestones and UAT handoff describe the old cut.
    const rework=inRework(v) && (isScheduledNotPublic(v) || v.lane==='approved');
    const scoped=unconfirmedCut(v), current=historyOnly||rework?null:scoped?relatedStage(v):currentProduction(v)[0], f=forecastView(v,now);
    const working = videoHasActiveWork(v);
    // Film-level live delta from Overview's progress24h when this cut's parent film moved; never invent cut %s.
    const pct = working ? videoProgressDelta(v, b || board) : null;
    const delta = pct && pct.label && pct.from != null && pct.to != null && pct.from !== pct.to
      ? `<span class="video-live-delta p24-delta${pct.down ? " down" : (pct.grew ? "" : " flat")}">${esc(pct.label)}</span>`
      : "";
    return row(v, `<span class="meta current-label">${scoped?'Related work: ':''}${esc(current?current.label:stage(v))}${blockedVideo(v)?' · <span class="blocked-word">Waiting for a step</span>':''}${working?' · <span class="working-word">Working now</span>':''}</span>${delta}${rework?'':milestoneProgress(v)}${reworkLine(v)}${rework?'':`<span class="meta outlook-line">UAT: ${esc(f.value)}</span>`}`, null, { working });
  }
  // One set of selectors feeds Overview and its linked lists. Jobs never stand in for videos.
  function uniqueVideos(vs) {
    const selected=new Map(), byKey=new Map();
    const score=v=>(isLive(v)?100:0)+(v.lane==='ready' && v.readyFor==='Ben'?20:0)+((v.youtube||{}).videoId?10:0)+(!/:OK:/.test(v.key||'')?2:0)+(v.production?1:0);
    for(const v of vs) if(v.key && (!byKey.has(v.key) || score(v)>score(byKey.get(v.key)))) byKey.set(v.key,v);
    for(const v of byKey.values()) {
      const id=(v.youtube||{}).videoId ? `yt:${v.youtube.videoId}` : v.key;
      if(!id) continue;
      if(!selected.has(id) || score(v)>score(selected.get(id))) selected.set(id,v);
    }
    return [...selected.values()];
  }
  function producingVideos(vs) {
    // Agent production only: To do / In progress / QA / Passed. UAT is Ben's; Backlog and YouTube lanes stay out.
    return uniqueVideos(vs).filter(v => ["todo", "progress", "qa", "passed"].includes(videoLane(v)));
  }
  function londonDay(at) {
    const p=Object.fromEntries(new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(at).map(x=>[x.type,x.value]));
    return `${p.year}-${p.month}-${p.day}`;
  }
  function weekDates(now) {
    const local=new Date(londonDay(now)+'T12:00:00Z');
    local.setUTCDate(local.getUTCDate()-((local.getUTCDay()+6)%7));
    const start=local.toISOString().slice(0,10);
    local.setUTCDate(local.getUTCDate()+7);const end=local.toISOString().slice(0,10);
    local.setUTCDate(local.getUTCDate()+7);return {start,end,nextEnd:local.toISOString().slice(0,10)};
  }
  function scheduledThisWeek(vs, now) {
    const {start,end}=weekDates(now);
    // Include a recorded overdue schedule until YouTube's readback says public; never include a mere air plan.
    const rows=uniqueVideos(vs).filter(v=>!isLive(v) && (v.youtube||{}).state==='scheduled')
      .flatMap(v=>schedule([v],-Infinity)).filter(r=>r.scheduled && !!(r.v.youtube||{}).publishAt);
    return rows.filter(r=>londonDay(r.at)>=start && londonDay(r.at)<end)
      .filter(r=>!/:OK:/.test(r.v.key) || (r.v.youtube||{}).videoId || !rows.some(other=>other!==r && (other.v.youtube||{}).videoId && other.at===r.at && other.v.channel===r.v.channel && other.v.type===r.v.type))
      .sort((a,b)=>a.at-b.at || a.v.key.localeCompare(b.v.key));
  }
  const routeView=()=>new URLSearchParams((location.hash||'').slice(1)).get('view')||'';
  function overviewModel(b, now) {
    const vs=uniqueVideos(((b.tracker||{}).videos)||[]), ready=forBen(vs), producing=producingVideos(vs);
    const jobs=new Map();
    for(const j of [...(((b.owb||{}).jobs)||[]),...vs.flatMap(v=>v.jobs||[])]) if(j.id && !jobs.has(j.id)) jobs.set(j.id,j);
    const all=[...jobs.values()], models=b.models||{};
    const age=(now-Date.parse(models.checkedAt||''))/MIN;
    const fresh=Number.isFinite(age) && age>=0 && age<=QUIET_MIN && models.fresh!==false;
    const workflow=b.workflow||{}, workflowAge=(now-Date.parse(workflow.at||''))/MIN;
    const states=Number.isFinite(workflowAge)&&workflowAge>=0&&workflowAge<=QUIET_MIN ? workflow.states||{} : {};
    for(const active of workflow.active||[]) {
      const id=active.id||active.job;
      if(!id || !['running','starting'].includes((states[id]||{}).state)) continue;
      const index=all.findIndex(j=>j.id===id), recorded=index>=0?all[index]:{};
      const current={...recorded,id,title:recorded.title||active.title,by:active.worker||active.agent||recorded.by,progress:active.progress||recorded.progress,phase:active.phase||active.mode,dispatchStartedAt:active.startedAt,dispatchExpiresAt:active.expiresAt};
      if(index>=0) all[index]=current; else all.push(current);
    }
    const jobState=j=>{const value=(states[j.id]||{}).state;return value==='starting'&&!(Date.parse(j.dispatchExpiresAt||'')>now)?'stalled':value;};
    const running=all.filter(j=>jobState(j)?['running','starting'].includes(jobState(j)):j.status==='claimed'),
      queued=all.filter(j=>jobState(j)?['queued','review'].includes(jobState(j)):j.status==='open'),
      held=all.filter(j=>jobState(j)?['waiting','stalled'].includes(jobState(j)):j.status==='blocked');
    const freshRunning=running.filter(j=>{
      const at=Math.max(...[j.claimedAt,j.dispatchStartedAt,(j.progress||{}).at,(j.last||{}).at].map(d=>Date.parse(d||'')).filter(Number.isFinite));
      return Number.isFinite(at) && now>=at && now-at<=QUIET_MIN*MIN;
    });
    const activeRunning=fresh?running:freshRunning, operationalFresh=fresh || freshRunning.length>0;
    const checksStale=!!((b.checksStatus)||{}).stale;
    const degraded=checksStale || !fresh || (models.models||[]).some(m=>['red','amber'].includes(m.status));
    const agents=(models.models||[]).filter(m=>AGENTS[m.id] && !String(m.id).startsWith('macbook'));
    const noCapacity=queued.length>0 && agents.length>0 && agents.every(m=>m.status==='red');
    const startupUnconfirmed=all.some(j=>j.phase==='starting'&&jobState(j)==='stalled');
    const status=!operationalFresh || startupUnconfirmed || (checksStale && !activeRunning.length) ? {text:'Attention needed',tone:'red'} : activeRunning.length ? {text:activeRunning.every(j=>j.phase==='starting')?'Starting':degraded?'Running · Limited':'Running',tone:degraded?'amber':'green'}
      : {text:noCapacity || held.length && !queued.length?'Attention needed':'Waiting',tone:noCapacity || held.length && !queued.length?'red':'amber'};
    return {vs,ready,producing,jobs:all,week:scheduledThisWeek(vs,now),fresh:operationalFresh,running:activeRunning,queued,held,status,startupUnconfirmed};
  }
  function recordedTaskProgress(j) {
    const p=j.progress || {}, step=Number(p.step), of=Number(p.of);
    return p.step!=null && p.of!=null && Number.isInteger(step) && Number.isInteger(of) && of>0 && step>=0 && step<=of ? {step,of} : null;
  }
  const jobRoute=id=>'#agents&job='+encodeURIComponent(id);
  const selectedJob=()=>new URLSearchParams((location.hash||'').slice(1)).get('job')||'';
  function activityVideoContext(b,j) {
    const videos=uniqueVideos(((b.tracker||{}).videos)||[]), keys=new Set();
    const add=job=>{
      for(const key of Array.isArray(job.taskKeys)?job.taskKeys:[]) if(typeof key==='string'&&/^(OWB|HOS):/.test(key)) keys.add(key);
      if(/^\d+$/.test(String(job.film||''))) keys.add(repoLabel(job.repo)+':'+String(job.film).padStart(3,'0'));
      for(const v of videos) if(v.key&&(v.jobs||[]).some(x=>x.id===job.id)) keys.add(v.key);
    };
    add(j);
    const parentId=j.recheck_of||(j.kind==='review'&&/^J\d{4}$/.test(j.ref||'')?j.ref:'');
    if(parentId) {
      const parent=(((b.owb||{}).jobs)||[]).find(x=>x.id===parentId);
      if(parent) add(parent);
    }
    const rows=[...keys].map(key=>({key,video:videos.find(v=>v.key===key)}));
    const label=row=>{
      const channel=chName(row.key.split(':')[0]);
      return row.video?`${row.video.title||row.key} · ${channel} · ${kind(row.video)}`:`${channel} · ${row.key.split(':')[1]} · title not recorded`;
    };
    return rows.length?{label:rows.slice(0,2).map(label).join(' / ')+(rows.length>2?` · +${rows.length-2} more videos`:''),count:rows.length,keys:rows.map(r=>r.key)}
      :{label:'Studio task · no video linked in the job record',count:0,keys:[]};
  }
  function activityCategory(b,j) {
    const text=String(j.title||'')+' '+String(j.remaining_action||'');
    if(/\b(?:dispatcher|frontend|schema|kanban|deployment|rollout|capacity|software|implementation|code patch|checker fix|worker repair|workflow (?:handoff )?(?:fixes?|repair|code))\b/i.test(text)) return {id:'engineering',label:'Engineering'};
    if(/\b(?:analytics|analytical|impressions|reach|CTR|retention|watch time|daily Studio read|collect(?:ed|ing)? metrics|rebuild the tracker|monthly (?:channel )?(?:improvement )?(?:report|review)|weekly .*audit)\b/i.test(text)) return {id:'analytics',label:'Analytics'};
    if(j.recheck_of || /\b(?:verify (?:the )?condition for|orphan-(?:review|blocked))\b/i.test(text)) return {id:'coordination',label:'Coordination'};
    if(activityVideoContext(b,j).count) return {id:'production',label:'Video production'};
    return {id:'operations',label:'Studio operations'};
  }
  function taskEstimate(j,now) {
    if(!j || j.phase==='starting') return null;
    const p=recordedTaskProgress(j), start=Date.parse(j.claimedAt||'');
    return (!p || p.step<p.of) && Number.isFinite(start) && start<=now && (p && p.step>0 && p.step<p.of || Number.isFinite(+j.estMin) && +j.estMin>0)
      ? etaOf({...j,progress:p || {step:0,of:0}},now) : null;
  }
  function activityEvidenceFresh(j,now) {
    return [j.claimedAt,j.dispatchStartedAt,(j.progress||{}).at,(j.last||{}).at].some(t=>{
      const at=Date.parse(t||'');return Number.isFinite(at)&&now>=at&&now-at<=10*MIN;
    }) || Date.parse(j.dispatchStartedAt||'')<=now && Date.parse(j.dispatchExpiresAt||'')>now;
  }
  // Film id + title for Active jobs (Ben, 6 Nov ~23:21) — never hide behind "Video production".
  function activityJobVideoLabel(b,j) {
    const ctx=activityVideoContext(b,j);
    if(!ctx||!ctx.count) return '';
    const videos=uniqueVideos(((b.tracker||{}).videos)||[]);
    const key=ctx.keys[0], video=videos.find(v=>v.key===key);
    const long=(/^([A-Z]+:\d{3})/.exec(key)||[])[1];
    const idLabel=(long||key||'').replace(/:/g,' ');
    if(video&&video.title) return `${idLabel} · ${video.title}`;
    if(ctx.count===1&&ctx.label&&!/title not recorded/i.test(ctx.label)) {
      const title=String(ctx.label).split(' · ')[0];
      return title?`${idLabel} · ${title}`:idLabel;
    }
    return idLabel||ctx.label||'';
  }
  function activityJobCard(b,j,now) {
    const starting=j.phase==='starting', p=starting?null:recordedTaskProgress(j), category=activityCategory(b,j);
    const e=taskEstimate(j,now);
    const eta=starting?'Claim pending':e? (e.over?'Over ETA':`~${durationText(e.min)} ETA`) : '';
    const agent=AGENTS[j.by]||j.by||'Unassigned';
    const steps=p?`${p.step} / ${p.of} steps (${pct(p)}%)`:(starting?'Starting…':'Progress n/a');
    const videoLabel=activityJobVideoLabel(b,j);
    const sub=videoLabel||category.label, plain=jobPlain(b,j);
    // Compact Active jobs row (Ben, 6 Nov ~23:05/23:21) — agent, id · video, steps/ETA, spinning icon, thin bar.
    return `<a class="ov-card active-job-card" href="${jobRoute(j.id)}" aria-label="Open job ${esc(j.id)} in Agents. ${esc(videoLabel||category.label)}">
      <span class="aj-icon" aria-hidden="true"></span>
      <div class="aj-main"><b>${esc(agent)} is ${starting?'starting':'working'}</b><span class="aj-sub aj-what">${esc(clip(plain,110))}</span><span class="aj-sub">${esc(sub)}</span></div>
      <div class="aj-right"><span class="aj-steps">${esc(steps)}</span>${eta?`<span class="aj-eta">${esc(eta)}</span>`:''}</div>
      ${p?`<div class="aj-bar" role="progressbar" aria-label="Recorded task steps, not video completion" aria-valuemin="0" aria-valuemax="${p.of}" aria-valuenow="${p.step}"><i style="width:${pct(p)}%"></i></div>`:''}
    </a>`;
  }
  function activityCard(b,now) {
    const s=overviewModel(b,now), jobs=s.running.slice().sort((a,b)=>Number(!!b.urgent)-Number(!!a.urgent));
    const head=`<div class="ov-section-head"><h2>Active jobs${jobs.length?` (${jobs.length})`:''}</h2>${jobs.length?`<span class="ov-live"><i aria-hidden="true"></i>Running now</span>`:''}</div>`;
    if(!jobs.length) return `<section class="overview-activity" aria-label="Active jobs">${head}<a class="ov-card aj-empty" href="#agents"><div><b>${s.startupUnconfirmed?'Worker startup could not be confirmed':s.queued.length?'Ready work waiting for dispatch':s.held.length?'No job running · work is waiting':'Studio waiting for next job'}</b>${(b.owb||{}).idleReason?`<span>${esc(b.owb.idleReason)}</span>`:''}${!s.fresh?'<span>Activity report is stale or missing</span>':''}</div><span class="chev" aria-hidden="true">›</span></a></section>`;
    // One compact card per running agent/job — never a single featured job + "+N others".
    return `<section class="overview-activity" aria-label="Active jobs">${head}<div class="ov-stack activity-stack">${jobs.map(j=>activityJobCard(b,j,now)).join('')}</div></section>`;
  }
  // Last 24 hours (Ben, 4 Nov 2026; film cards 6 Nov 2026): headline counts, then one quiet card per film.
  // Checklist (Ben, 6 Nov 2026): remaining-to-go-live + today green / yesterday gray; display-only. Review owns real ticks.
  // Glance strip (Ben, 6 Nov evening): done today, left, can't run, next four going live — checklist behind a disclosure.
  function p24JobLive(j) {
    const status=j&&j.status, wait=j&&j.waitKind;
    if(wait==='after') return 'after earlier work';
    if(wait==='blocker'||status==='blocked') return 'needs something';
    if(!status||status==='done'||status==='todo') return '';
    if(status==='claimed') return 'in progress';
    return status;
  }
  function p24JobMark(j) {
    const status=j&&j.status, when=j&&j.when, wait=j&&j.waitKind;
    if(status==='done'&&when==='yesterday') return {cls:'is-done-yesterday', label:'Done yesterday'};
    if(!status||status==='done') return {cls:'is-done', label:'Done today'};
    if(status==='claimed'&&wait!=='after') return {cls:'is-progress', label:'In progress'};
    if(wait==='after') return {cls:'is-waiting', label:'Waiting on earlier work'};
    if(wait==='blocker'||status==='blocked') return {cls:'is-waiting', label:'Needs something first'};
    return {cls:'is-open', label:'Open'};
  }
  function p24JobLine(j) {
    const mark=p24JobMark(j);
    const stage=j.stage&&j.kind!=='stage'?`<span class="p24-job-stage">${esc(j.stage)}</span>`:'';
    const prog=j.progress&&j.progress.of?`<span class="p24-job-prog">${j.progress.step||0} of ${j.progress.of}</span>`:'';
    const liveLabel=p24JobLive(j);
    const live=liveLabel?`<span class="p24-job-live">${esc(liveLabel)}</span>`:'';
    const why=j.why?`<span class="p24-job-why wrap">${esc(j.why)}</span>`:'';
    const id=j.id?`<b>${esc(j.id)}</b> `:'';
    const aria=`${mark.label}: ${[j.id,j.title,j.why].filter(Boolean).join(' ')}`.trim();
    // In-progress rows get a spinner so the expanded checklist names the live job (Ben, 6 Nov ~23:21).
    const markEl=mark.cls==='is-progress'
      ?`<span class="p24-job-spinner" role="img" aria-label="In progress"></span>`
      :`<span class="p24-check" aria-hidden="true"></span>`;
    return `<li class="p24-job ${mark.cls}${j.kind==='stage'?' is-stage':''}${j.waitKind?' is-'+esc(j.waitKind):''}" data-job-state="${esc(mark.cls.replace(/^is-/,''))}" aria-label="${esc(aria)}">
      ${markEl}
      <span class="p24-job-main">${id}<span class="p24-title wrap">${esc(j.title||'')}</span>${why}</span>${stage}${prog}${live}
    </li>`;
  }
  function p24MovedStatus(m) {
    if(m.milestones<0) return `↺ reopened · ${m.from}% → ${m.to}%`;
    return `${m.from}% → ${m.to}%`;
  }
  // Live boards may still have the older films[] shape (count + last, no items/status). Always merge moved[].
  function p24MergeFilms(films, moved) {
    const by=new Map();
    for(const f of films||[]){
      const key=f.film||f.key; if(!key) continue;
      by.set(key,{...f,film:key});
    }
    for(const m of moved||[]){
      if(!m.key) continue;
      const status=p24MovedStatus(m), closed=m.milestones>0;
      const cur=by.get(m.key);
      if(cur){
        by.set(m.key,{...cur,from:m.from,to:m.to,milestones:m.milestones,closed,status,title:cur.title||m.title});
      }else{
        by.set(m.key,{film:m.key,title:m.title,from:m.from,to:m.to,milestones:m.milestones,closed,status,items:[],jobs:0,last:''});
      }
    }
    return [...by.values()];
  }
  // Overview film cards follow studio focus (queue → board.owb.focus). Empty focus = no filter.
  function p24FocusSet(b) {
    const raw=((b&&b.owb)||{}).focus||[];
    const home=(typeof homeChannel==='function'&&homeChannel().label)||'OWB';
    const set=new Set();
    for(const x of raw){
      const s=String(x||'').trim(); if(!s) continue;
      set.add(s);
      if(/^\d{3}$/.test(s)) set.add(home+':'+s);
      const m=/^([A-Za-z]+):(\d{3})$/.exec(s);
      if(m){ set.add(m[1].toUpperCase()+':'+m[2]); set.add(m[2]); }
    }
    return set;
  }
  function p24InFocus(film, focus) {
    if(!focus||!focus.size) return true;
    const key=String(film||'');
    if(focus.has(key)) return true;
    const m=/^([A-Z]+):(\d{3})$/.exec(key);
    return !!(m&&(focus.has(m[2])||focus.has(m[1]+':'+m[2])));
  }
  // Can't-run that Ben himself must clear (UAT/watch, money, login/device). Pipeline "after" waits,
  // parked-for-Chief, and Chief: leftovers are studio work — not Needs attention (Ben, 6 Nov ~23:20).
  function p24NeedsBenAttention(j) {
    if(!j || j.kind==='stage' || j.status==='done' || j.status==='todo') return false;
    if(j.waitKind==='after') return false;
    const title=String(j.title||'');
    const hold=j.hold||{};
    const holdType=String(hold.type||'').toLowerCase();
    const why=String(j.why||'');
    const blob=[title, why, j.result, hold.condition, j.remaining_action].filter(Boolean).join(' ');
    if(j.awaits_ben || j.needs==='ben' || holdType==='ben') return true;
    // An open job with no hold and no wait is studio work that can run now, even when its title says it will
    // stage something "for Ben UAT watch" (8 Nov 2026: J2404 showed as "1 job can't run yet").
    if(j.status!=='blocked' && !holdType && !j.waitKind) return false;
    if(/\bNeeds Ben\b/i.test(why) || /\bNeeds Ben\b/i.test(blob)) return true;
    if(/\bwaiting for (?:ben|you)(?:\s+to)?\b|\bben to (?:watch|uat|review|ok|approve)\b|\bfor (?:your|ben(?:'s)?) (?:watch|uat|review|approval)\b|\bready for (?:your )?(?:uat|watch|review)\b/i.test(blob)) return true;
    if(/\b(?:top-?ups?|buy credits|real money|enable (?:paid )?overage|charge (?:the )?card|spend(?:ing)? money)\b/i.test(blob)) return true;
    if(/\b(?:google )?password\b|\b2fa\b|\bsign[- ]?in\b|\bhis (?:voice|device|phone|login)\b|\bonly ben can\b/i.test(blob)) return true;
    if(String(j.kind||'').toLowerCase()==='chief' || /^Chief:/i.test(title)) return false;
    if(/parked for Chief/i.test(blob)) return false;
    if(/\bWill run automatically after\b/i.test(why||blob)) return false;
    return false;
  }
  function p24IsCantRunItem(j) {
    if(!j || j.kind==='stage' || j.status==='done') return false;
    // `after` alone is not a wait: the server sets waitKind while the predecessor is still open (8 Nov 2026:
    // J2404 counted as can't-run although J2403 was done).
    return !!(j.waitKind || j.status==='blocked'
      || j.awaits_ben || j.needs==='ben' || ((j.hold||{}).type&&String(j.hold.type).toLowerCase()==='ben'));
  }
  function p24FilmCounts(f, items) {
    const list=items!==undefined?items:(f.items||[]);
    const useItems=items!==undefined||!!(f.items&&f.items.length);
    const doneToday=useItems
      ? list.filter(j=>j&&j.status==='done'&&j.when==='today').length
      : (f.doneToday!=null?f.doneToday:0);
    const left=useItems
      ? list.filter(j=>j&&j.status!=='done').length
      : (f.left!=null?f.left:0);
    // Ben-facing can't-run only — server `blocked` still includes after/Chief waits.
    const blocked=list.filter(j=>p24IsCantRunItem(j)&&p24NeedsBenAttention(j)).length;
    return {doneToday, left, blocked};
  }
  function p24FilmLabel(film) {
    const key=String(film||'');
    const short=/^([A-Z]+):(\d{3}):S:/i.exec(key);
    if(short) return `${short[1].toUpperCase()} ${short[2]} Short`;
    const long=/^([A-Z]+):(\d{3})$/i.exec(key);
    if(long) return `${long[1].toUpperCase()} ${long[2]}`;
    return key.replace(/:/g,' ');
  }
  function p24FilmMatchesJob(filmKey, b, j) {
    if(!j||!filmKey) return false;
    const keys=(activityVideoContext(b,j).keys)||[];
    if(keys.includes(filmKey)) return true;
    const focus=new Set([filmKey]);
    if(keys.some(k=>k===filmKey||p24InFocus(k, focus))) return true;
    if(/^\d+$/.test(String(j.film||''))){
      const home=(typeof repoLabel==='function'?repoLabel(j.repo):'OWB')+':'+String(j.film).padStart(3,'0');
      if(home===filmKey||String(filmKey).startsWith(home+':')||String(filmKey)===home) return true;
    }
    return false;
  }
  function p24JobFromTracker(j) {
    if(!j) return null;
    return {
      id:j.id, title:j.title||j.remaining_action||'', status:j.status||'open',
      stage:j.stage||'', progress:j.progress||null, when:j.when,
      why:j.why, waitKind:j.waitKind, after:j.after, afterChain:j.afterChain,
      recheck_of:j.recheck_of, ref:j.ref, awaits_ben:j.awaits_ben,
      needs:j.needs, hold:j.hold, kind:j.kind,
    };
  }
  function p24NormJobId(id) {
    const m=/\b(J\d{3,5})\b/i.exec(String(id||''));
    return m?m[1].toUpperCase():'';
  }
  // Jobs that must finish before this one (appear above it): after / afterChain / "will run after JX".
  function p24JobDependsOn(j) {
    const out=[];
    const add=id=>{ const n=p24NormJobId(id); if(n&&!out.includes(n)) out.push(n); };
    const after=j&&j.after;
    if(Array.isArray(after)) after.forEach(add);
    else if(after) add(after);
    for(const p of (j&&j.afterChain)||[]){
      if(p&&typeof p==='object') add(p.id);
      else add(p);
    }
    const blob=[j&&j.why, j&&j.title].filter(Boolean).join(' ');
    // "Will run automatically after J2089 (…)" / "after J2141 and J2142"
    const chunk=/\bafter\s+([^.;\n]+)/i.exec(blob);
    if(chunk) for(const m of chunk[1].matchAll(/\b(J\d{3,5})\b/gi)) add(m[1]);
    return out;
  }
  // Jobs this one unblocks (this job appears above them): recheck_of / "Verify condition for JX".
  function p24JobPrecedesTargets(j) {
    const out=[];
    const add=id=>{ const n=p24NormJobId(id); if(n&&!out.includes(n)) out.push(n); };
    if(j&&j.recheck_of) add(j.recheck_of);
    const title=String((j&&j.title)||'');
    const m=/Verify(?:\s+the)?\s+condition\s+for\s+(J\d{3,5})/i.exec(title);
    if(m) add(m[1]);
    if(j&&j.kind==='review'&&/^J\d{3,5}$/i.test(String(j.ref||''))) add(j.ref);
    return out;
  }
  function p24ItemRank(j) {
    const cls=p24JobMark(j).cls;
    if(cls==='is-progress') return 0;
    if(cls==='is-open') return 1;
    if(cls==='is-waiting') return 2;
    if(cls==='is-done') return 3;
    if(cls==='is-done-yesterday') return 4;
    return 2;
  }
  // Top-to-bottom = run / hierarchy order, not raw job-id order (Ben, 6–7 Nov 2026).
  // A before B; "Verify condition for JX" above JX; waiting-after jobs stay visible below their named earlier jobs.
  function p24SortFilmItems(items) {
    const list=(items||[]).filter(Boolean);
    const stages=list.filter(j=>j.kind==='stage'||!j.id);
    const nodes=list.filter(j=>j.id&&j.kind!=='stage');
    const byId=new Map(nodes.map(j=>[String(j.id).toUpperCase(), j]));
    const ids=[...byId.keys()];
    const succ=new Map(ids.map(i=>[i, []]));
    const indeg=new Map(ids.map(i=>[i, 0]));
    const addEdge=(a,b)=>{
      a=String(a).toUpperCase(); b=String(b).toUpperCase();
      if(!byId.has(a)||!byId.has(b)||a===b) return;
      if((succ.get(a)||[]).includes(b)) return;
      succ.get(a).push(b);
      indeg.set(b,(indeg.get(b)||0)+1);
    };
    for(const j of nodes){
      const id=String(j.id).toUpperCase();
      for(const dep of p24JobDependsOn(j)) addEdge(dep, id);
      for(const tgt of p24JobPrecedesTargets(j)) addEdge(id, tgt);
    }
    const indexOf=new Map(nodes.map((j,i)=>[String(j.id).toUpperCase(), i]));
    const cmp=(a,b)=>p24ItemRank(byId.get(a))-p24ItemRank(byId.get(b))||indexOf.get(a)-indexOf.get(b);
    const ready=ids.filter(i=>(indeg.get(i)||0)===0).sort(cmp);
    const out=[], seen=new Set();
    while(ready.length){
      const i=ready.shift();
      if(seen.has(i)) continue;
      seen.add(i);
      out.push(byId.get(i));
      for(const s of succ.get(i)||[]){
        indeg.set(s,(indeg.get(s)||0)-1);
        if(indeg.get(s)===0){ ready.push(s); ready.sort(cmp); }
      }
    }
    for(const j of nodes){
      if(!seen.has(String(j.id).toUpperCase())) out.push(j);
    }
    return out.concat(stages);
  }
  // When progress24h items are empty on a pulsing film, fill from tracker + claimed owb jobs (Ben, 6 Nov ~23:33).
  function p24HydrateFilmItems(f, b) {
    const filmKey=String((f&&f.film)||'');
    const byId=new Map();
    const add=j=>{
      if(!j) return;
      const id=j.id?String(j.id):`__anon_${byId.size}`;
      const cur=byId.get(id);
      if(!cur) byId.set(id, j);
      else if(j.status==='claimed'&&cur.status!=='claimed') byId.set(id, {...cur, ...j, status:'claimed'});
    };
    for(const j of (f&&f.items)||[]) add(j);
    if(b&&filmKey){
      for(const v of uniqueVideos((((b.tracker)||{}).videos)||[])){
        if(v.key!==filmKey) continue;
        for(const j of v.jobs||[]) add(p24JobFromTracker(j));
      }
      for(const j of (((b.owb)||{}).jobs)||[]){
        if(!j||j.status!=='claimed') continue;
        if(!p24FilmMatchesJob(filmKey, b, j)) continue;
        add({id:j.id, title:j.title||j.remaining_action||'', status:'claimed', stage:j.stage||'',
          progress:j.progress||null, recheck_of:j.recheck_of, ref:j.ref, after:j.after, kind:j.kind});
      }
    }
    return p24SortFilmItems([...byId.values()]);
  }
  // True only when a job for this film is claimed / in progress (Ben, 6 Nov ~22:58).
  // Open, waiting, and "will run after …" do not count.
  function p24FilmHasActiveWork(f, b) {
    const items=f.items||[];
    if(items.some(j=>j&&j.kind!=='stage'&&p24JobMark(j).cls==='is-progress')) return true;
    if(!b) return false;
    const filmKey=String(f.film||'');
    if(!filmKey) return false;
    const focus=new Set([filmKey]);
    for(const v of ((b.tracker||{}).videos)||[]){
      if(!(v.key===filmKey||p24InFocus(v.key, focus))) continue;
      if((v.jobs||[]).some(j=>j&&j.status==='claimed')) return true;
    }
    for(const j of (((b.owb)||{}).jobs)||[]){
      if(!j||j.status!=='claimed') continue;
      const keys=(activityVideoContext(b,j).keys)||[];
      if(keys.some(k=>k===filmKey||p24InFocus(k, focus))) return true;
    }
    return false;
  }
  function p24FilmPct(f) {
    const from=f.from!=null?+f.from:null, to=f.to!=null?+f.to:(f.pct!=null?+f.pct:null);
    const grew=from!=null&&to!=null&&to>from;
    const down=from!=null&&to!=null&&to<from;
    let label='';
    if(from!=null&&to!=null&&from!==to) label=`${from}% → ${to}%`;
    else if(to!=null) label=`${to}%`;
    else if(f.status&&/\d+%/.test(f.status)&&!/worked on, no stage closed/i.test(f.status)) label=String(f.status).replace(/^↺ reopened · /,'');
    const bar=to!=null?Math.max(0,Math.min(100,to)):(from!=null?Math.max(0,Math.min(100,from)):0);
    return {from, to, grew, down, label, bar};
  }
  function p24FilmCard(f, b) {
    const items=p24HydrateFilmItems(f, b);
    const name=p24FilmLabel(f.film);
    const closed=f.closed||(f.milestones!=null&&f.milestones>0);
    const active=p24FilmHasActiveWork({...f, items}, b);
    const counts=p24FilmCounts(f, items);
    const pctInfo=p24FilmPct(f);
    const stages=((f.pctReason||'').split('·')[0]||'').trim()
      ||(f.doneCount!=null?`${f.doneCount} of ${f.total||9} stages`:'');
    const meta=[stages, `Done ${counts.doneToday}`, `Left ${counts.left}`, `Can't run ${counts.blocked}`].filter(Boolean).join(' · ');
    const deltaCls=pctInfo.down?' down':(pctInfo.grew?'':' flat');
    const delta=pctInfo.label||(closed?'':'—');
    const jobs=items.map(p24JobLine).join('')
      ||(f.last?`<li class="p24-job is-open" data-job-state="open" aria-label="Open: ${esc(f.last)}"><span class="p24-check" aria-hidden="true"></span><span class="p24-job-main"><span class="p24-title wrap">${esc(f.last)}</span></span></li>`:'');
    const earlier=f.earlierDone>0?`<p class="muted p24-earlier">${f.earlierDone} earlier job${f.earlierDone===1?'':'s'} already done</p>`:'';
    const n=items.length||(f.last?1:0)||(active&&jobs?1:0);
    const cls=`ov-card p24-film-card${active?' is-working':''}${pctInfo.grew?' is-grew':''}${!pctInfo.grew?' is-flat':''}`;
    const dot=active?`<span class="p24-working-dot" role="img" aria-label="A job is in progress on this film"></span>`:'';
    // Explicit Videos jump — separate from expand/collapse (Ben, 7 Nov 2026).
    // Parent film key only (OWB:029), never a Short's YouTube id suffix.
    const jumpFilm = videoFilmKey({ key: f.film }) || f.film;
    const jump=`<a class="p24-videos-jump" href="${esc(videosJumpHref(jumpFilm))}" data-videos-jump="${esc(jumpFilm)}">See on Videos <span aria-hidden="true">›</span></a>`;
    // Compact resting row (id, title, %, bar, one-line meta). Tap/expand opens the jobs checklist (Ben, 6 Nov ~23:07).
    const compact=`${dot}
      <div class="p24-film-top">
        <div class="p24-film-left"><b class="p24-film">${esc(name)}</b><p class="p24-film-title">${esc(f.title||'')}</p></div>
        <div class="p24-film-right"><span class="p24-delta${deltaCls}">${esc(delta)}</span>
          <div class="p24-film-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pctInfo.bar}" aria-label="Film stage progress ${pctInfo.bar}%"><i style="width:${pctInfo.bar}%"></i></div>
        </div>
      </div>
      <p class="p24-film-meta">${esc(meta)}</p>
      ${jump}`;
    // Pulsing rows must always expand — never a bare article while work is in progress (Ben, 6 Nov ~23:33).
    if(!jobs && !active) return `<article class="${cls}">${compact}</article>`;
    const list=jobs||`<li class="p24-job is-progress" data-job-state="progress" aria-label="In progress"><span class="p24-job-spinner" role="img" aria-label="In progress"></span><span class="p24-job-main"><span class="p24-title wrap">Job in progress</span></span></li>`;
    return `<details class="${cls} p24-check-fold" aria-label="Jobs checklist (${n||1})">
      <summary class="p24-film-summary">${compact}<span class="p24-film-expand" aria-hidden="true">›</span></summary>
      <ul class="p24-job-list" role="list">${list}</ul>${earlier}
    </details>`;
  }
  // Keys for films that currently have claimed / in-progress work (live board + checklist).
  function p24ActiveFilmKeys(b) {
    const keys=new Set();
    const add=k=>{
      if(!k) return;
      keys.add(k);
      const m=/^([A-Z]+:\d{3})/.exec(String(k));
      if(m) keys.add(m[1]);
    };
    const p=b&&b.progress24h;
    for(const f of p24MergeFilms((p&&p.films)||[],(p&&p.moved)||[])){
      if(p24FilmHasActiveWork(f, b)) add(f.film);
    }
    for(const j of (((b&&b.owb)||{}).jobs)||[]){
      if(!j||j.status!=='claimed') continue;
      for(const k of (activityVideoContext(b,j).keys)||[]) add(k);
    }
    for(const v of (((b&&b.tracker)||{}).videos)||[]){
      if((v.jobs||[]).some(j=>j&&j.status==='claimed')) add(v.key);
    }
    return keys;
  }
  // Focus films first, then any film with claimed work even outside focus (Ben, 6 Nov ~23:21).
  // Does not dump every film that merely had recent work.
  function p24WorkingFilms(b) {
    const p=b&&b.progress24h; if(!p) return [];
    const focus=p24FocusSet(b);
    const merged=p24MergeFilms(p.films,p.moved);
    const by=new Map(merged.map(f=>[f.film,f]));
    const out=[], seen=new Set();
    for(const f of merged){
      if(focus.size&&!p24InFocus(f.film, focus)) continue;
      out.push(f); seen.add(f.film);
    }
    const videos=uniqueVideos((((b.tracker)||{}).videos)||[]);
    for(const key of p24ActiveFilmKeys(b)){
      if(seen.has(key)) continue;
      // Keep both the long and the Short when both are active — do not drop one (Ben, 6 Nov ~23:33).
      if(by.has(key)){ out.push(by.get(key)); seen.add(key); continue; }
      const video=videos.find(v=>v.key===key);
      if(!video) continue;
      const claimed=(video.jobs||[]).filter(j=>j&&j.status==='claimed').map(j=>({
        id:j.id, title:j.title||j.remaining_action||'', status:'claimed', stage:j.stage||'',
        progress:j.progress||null,
      }));
      out.push({film:key, title:video.title||'', items:claimed, doneToday:0, left:claimed.length, blocked:0, jobs:claimed.length});
      seen.add(key);
    }
    return out;
  }
  function p24BenBlockedJobs(p, films) {
    const g=(p&&p.glance)||{};
    const list=films||[];
    const filmKeys=new Set(list.map(f=>f.film).filter(Boolean));
    const fromGlance=(g.blockedJobs||[])
      .filter(j=>!filmKeys.size||filmKeys.has(j.film)||p24InFocus(j.film, filmKeys))
      .filter(p24NeedsBenAttention);
    if(fromGlance.length) return fromGlance;
    const out=[];
    for(const f of list){
      for(const j of f.items||[]){
        if(!(p24IsCantRunItem(j)&&p24NeedsBenAttention(j))) continue;
        out.push({id:j.id||'', film:f.film, title:j.title||'', status:j.status||'blocked', waitKind:j.waitKind, why:j.why||''});
      }
    }
    return out;
  }
  function p24GlanceCounts(p, films) {
    const list=films||p.films||[];
    // Prefer counts from the cards on screen so focus filtering never leaves glance inflated.
    const doneToday=list.reduce((n,f)=>n+(p24FilmCounts(f).doneToday||0),0);
    const left=list.reduce((n,f)=>n+(p24FilmCounts(f).left||0),0);
    const blockedJobs=p24BenBlockedJobs(p, list);
    const blockedFromFilms=list.reduce((n,f)=>n+(p24FilmCounts(f).blocked||0),0);
    const blocked=blockedFromFilms||blockedJobs.length;
    return {doneToday, left, blocked, blockedJobs};
  }
  // Last 24h headlines only — can't-run detail lives in Needs attention (Ben, 6 Nov ~23:05).
  function p24Glance(p, films) {
    const {doneToday, left, blocked}=p24GlanceCounts(p, films);
    return `<div class="ov-card p24-glance" aria-label="Studio glance">
      <div class="p24-glance-stats"><div><b>${doneToday}</b><span>Done today</span></div><div><b>${left}</b><span>Left to go live</span></div><div><b>${blocked}</b><span>Can't run yet</span></div></div>
    </div>`;
  }
  function checksStaleBanner(b) {
    const cs=(b&&b.checksStatus)||{};
    if(!cs.stale) return '';
    const raw=cs.lastReadAt||cs.failedSince||'';
    const hm=cs.sinceHm||(Date.parse(raw)?new Date(Date.parse(raw)).toLocaleTimeString('en-GB',{timeZone:'Europe/London',hour:'2-digit',minute:'2-digit'}):'');
    const msg=cs.message||(hm?`ticks not read since ${hm}`:'ticks not read');
    return `<p class="ov-card checks-stale" role="status"><span class="tag amber">⚠ ${esc(msg)}</span> Your approvals stay saved in the store and will show once the Mini reads them again.</p>`;
  }
  function needsAttentionBanner(b) {
    const p=b&&b.progress24h; if(!p) return '';
    const films=p24WorkingFilms(b);
    const {blockedJobs}=p24GlanceCounts(p, films);
    if(!blockedJobs.length) return '';
    const n=blockedJobs.length;
    const list=blockedJobs.map(j=>{
      const line=j.why||j.title||'';
      return `<li><b>${esc(j.id||'')}</b> <span class="p24-title wrap">${esc(line)}</span></li>`;
    }).join('');
    return `<details class="overview-attention" aria-label="Needs attention">
      <summary><span class="att-icon" aria-hidden="true"></span><span class="att-copy"><b>Needs attention</b><span>${n} job${n===1?'':'s'} can't run yet</span></span><span class="att-chev" aria-hidden="true">›</span></summary>
      <ul class="p24-glance-list att-list">${list}</ul>
    </details>`;
  }
  // One honest list of what is stuck (Ben, 24 Nov 2026: "the reason why jobs are being missed, and why jobs are
  // building up in past and not being moved on"): agents that are out and when they are back, jobs past their due
  // time, and jobs blocked for more than three days. Each line is plain words; the job page has the detail.
  function stuckModel(b, now) {
    const t = Number(now) || Date.now();
    const models = (((b || {}).models || {}).models || []).filter(m => m && m.status === 'red' && !['elevenlabs', 'vertex'].includes(m.id));
    const out = models.map(m => {
      const back = m.until ? Date.parse(m.until) : NaN;
      return {name: m.name || m.id, why: clip(String(m.why || 'out'), 110), back: Number.isFinite(back) && back > t ? back : null};
    });
    const live = (((b || {}).owb || {}).jobs || []).filter(j => j && ['open', 'blocked'].includes(j.status) && !j.recheck_of);
    const due = j => { const d = Date.parse(j.due || ''); return Number.isFinite(d) ? d : null; };
    const overdue = live.filter(j => due(j) !== null && due(j) < t).sort((x, y) => due(x) - due(y));
    const born = j => { const d = Date.parse(j.created_at || ''); return Number.isFinite(d) ? d : null; };
    const DAY = 864e5;
    // A job waiting for a set time (a film going public, a 48-hour read) is on schedule, not stuck.
    const scheduled = j => { const h = j.hold || {}; const c = Date.parse(h.check_at || ''); return ['date', 'public', 'test'].includes(h.type) && Number.isFinite(c) && c > t; };
    const stale = live.filter(j => j.status === 'blocked' && born(j) !== null && t - born(j) > 3 * DAY && !overdue.includes(j) && !scheduled(j))
      .sort((x, y) => born(x) - born(y));
    // J4109: blocked on Ben with nothing left for him to answer (his OK is in). Same rule as workflow_state.answered_ben_hold.
    const asks = a => Array.isArray(a) ? a.length > 0 : !!(a && typeof a === 'object' && Object.keys(a).length);
    const ownRe = /signs?[- ]?(?:back )?in|signed[- ]?in|logs?[- ]?in|password|2fa|two-factor|top-?up|\bbuy\b|purchase|subscri|£\s*[1-9]/i;
    const answered = live.filter(j => { const h = j.hold || {}; return j.status === 'blocked' && h.type === 'ben' && j.needs !== 'ben' && !asks(j.awaits_ben)
      && (asks(j.awaits_was) || !ownRe.test(String(h.condition || ''))); });
    return {out, overdue, stale, answered, now: t};
  }
  function stuckSection(b, now) {
    const m = stuckModel(b, now);
    const n = m.out.length + m.overdue.length + m.stale.length + m.answered.length;
    if (!n) return '';
    const hrs = ms => { const h = Math.round(ms / 36e5); return h < 48 ? `${h} h` : `${Math.round(h / 24)} days`; };
    const when = ms => new Date(ms).toLocaleString('en-GB', {weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit', timeZone: 'Europe/London'});
    const jobLine = (j, note) => `<li><a href="#job=${esc(j.id)}"><span class="p24-title wrap">${esc(clip(jobPlain(b, j) || j.title || j.id, 110))}</span></a> <span class="muted">${esc(note)}</span></li>`;
    const parts = [];
    if (m.out.length) parts.push(`<h3>Agents out</h3><ul class="p24-glance-list att-list">${m.out.map(a => `<li><b>${esc(a.name)}</b> <span class="muted">${a.back ? 'back ' + esc(when(a.back)) : 'no return time'} · ${esc(a.why)}</span></li>`).join('')}</ul>`);
    if (m.overdue.length) parts.push(`<h3>Past their due time (${m.overdue.length})</h3><ul class="p24-glance-list att-list">${m.overdue.slice(0, 8).map(j => jobLine(j, `${hrs(m.now - Date.parse(j.due))} late · ${j.status === 'blocked' ? 'waiting' : 'queued'}`)).join('')}</ul>`);
    if (m.answered.length) parts.push(`<h3>Blocked on Ben, but his OK is in (${m.answered.length})</h3><ul class="p24-glance-list att-list">${m.answered.slice(0, 8).map(j => jobLine(j, 'nothing left for Ben: the Chief closes or reopens it')).join('')}</ul>`);
    if (m.stale.length) parts.push(`<h3>Waiting more than 3 days (${m.stale.length})</h3><ul class="p24-glance-list att-list">${m.stale.slice(0, 8).map(j => jobLine(j, `waiting ${hrs(m.now - Date.parse(j.created_at))}`)).join('')}</ul>`);
    const bits = [m.answered.length ? `${m.answered.length} answered by Ben, still held` : '', m.overdue.length ? `${m.overdue.length} late` : '', m.stale.length ? `${m.stale.length} waiting 3+ days` : '', m.out.length ? `${m.out.length} agent${m.out.length === 1 ? '' : 's'} out` : ''].filter(Boolean).join(' · ');
    return `<details class="overview-attention overview-stuck" aria-label="Stuck">
      <summary><span class="att-icon" aria-hidden="true"></span><span class="att-copy"><b>Stuck</b><span>${esc(bits)}</span></span><span class="att-chev" aria-hidden="true">›</span></summary>
      <div class="stuck-body">${parts.join('')}</div>
    </details>`;
  }
  function workingOnNowBody(b) {
    const p=b.progress24h; if(!p) return '';
    const focus=p24FocusSet(b);
    const films=p24WorkingFilms(b);
    const filmCards=films.map(f=>p24FilmCard(f, b)).join('');
    const base=focus.size?'Working on now':'Videos that had work';
    const filmsH=films.length?`${base} (${films.length})`:base;
    if(!filmCards) return {h:filmsH, n:0, html:`<p class="muted p24-note">No video work in this window${p.hours?'':' yet (first reading)'}.</p>`};
    return {h:filmsH, n:films.length, html:`<div class="ov-stack p24-films">${filmCards}</div>`};
  }
  function workingOnNow(b) {
    const body=workingOnNowBody(b); if(!body) return '';
    return `<section class="overview-p24 overview-working" aria-label="Working on now"><div class="ov-section-head"><h2>${body.h}</h2></div>${body.html}</section>`;
  }
  function p24TotalsBody(b) {
    const p=b.progress24h; if(!p) return '';
    const studio=(p.studio||[]).map(p24JobLine).join('');
    const studioN=p.otherJobs!=null?p.otherJobs:(p.studio||[]).length;
    return `<div class="ov-card p24-head">
      <div class="p24-stats"><div><b>${p.videoJobs!=null?p.videoJobs:(p.jobsDone||0)}</b><span>Video jobs finished</span></div><div><b>${p.milestones||0}</b><span>Milestones done</span></div><div><b>${(p.moved||[]).filter(m=>m.milestones>0).length}</b><span>Videos moved forward</span></div></div>
      ${p.videoJobs!=null?`<p class="muted p24-agents${p.jobsDone&&p.videoJobs/p.jobsDone<0.3?' p24-warn':''}">${p.videoJobs} of ${p.jobsDone||0} jobs were on videos (${p.jobsDone?Math.round(p.videoJobs/p.jobsDone*100):0}%); the rest kept the studio running.</p>`:''}
      </div>
      ${studio||studioN?`<details class="p24-more p24-studio"><summary>Studio-wide (${studioN||(p.studio||[]).length} job${(studioN||(p.studio||[]).length)===1?'':'s'})</summary><ul class="p24-job-list" role="list">${studio||`<li class="muted">No job titles recorded.</li>`}</ul></details>`:''}`;
  }
  function p24Totals(b) {
    const body=p24TotalsBody(b); if(!body) return '';
    return `<section class="overview-p24 overview-p24-stats" aria-label="Studio totals"><div class="ov-section-head"><h2>Studio totals</h2></div>${body}</section>`;
  }
  // Machines (Ben, 4 Nov 2026): what the Mini and the MacBook are on now, and jobs each finished in 24 h.
  // Queue forecast (Ben, 5 Nov 2026: "waiting for this particular agent to be free, number 4 in the queue ... a time").
  // Overview tidy (Ben, 6 Nov 2026): drop per-machine By splits / Agents here / min-per-job / idle empty agent rows;
  // show last-seen only when stale (~30+ min); wrap queue clear times; plain-English unavailable reasons.
  const SEEN_STALE_MIN = 30;
  function qWhen(t) {
    const d=Date.parse(t); if(!d) return '';
    const day=x=>new Date(x).toLocaleDateString('en-GB',{timeZone:'Europe/London',weekday:'long'});
    const hm=new Date(d).toLocaleTimeString('en-GB',{timeZone:'Europe/London',hour:'2-digit',minute:'2-digit'});
    return (day(d)===day(Date.now())?'':day(d)+' ')+hm;
  }
  function forecastLine(b, j) {
    const q=(b&&b.queueForecast)||{}, f=j&&(q.jobs||{})[j.id];
    if(f) return `Next for ${AGENTS[f.agent]||f.agent} · #${f.pos} in line · starts about ${qWhen(f.startAt)}`;
    const why=j&&(q.noAgent||{})[j.id];
    return why?why.charAt(0).toUpperCase()+why.slice(1):'';
  }
  // Traffic light: green = working, amber = waiting/available, red = idle / down / blocked (Ben, 6 Nov ~22:14).
  function machineTraffic(r) {
    const n=(r.now||[]).length;
    const st=String(r.state||'').toLowerCase();
    if(n>0||st==='running'||st==='working') return {light:'green', word:'Working', count:n||1};
    if(st==='error'||st==='down') return {light:'red', word:'Down', count:0};
    if(st==='busy'||st==='waiting') return {light:'amber', word:'Waiting', count:0};
    // Up with nothing on it → idle (red). Available-with-queue is rare on machines; keep amber for explicit waiting.
    return {light:'red', word:'Idle', count:0};
  }
  const MACHINE_ORDER=[
    {id:'mini', short:'Mini', name:'Mac mini'},
    {id:'macbook', short:'MacBook', name:'MacBook Pro'},
    {id:'cloud', short:'Claude', name:'Claude (cloud)'},
    {id:'grok', short:'Grok', name:'Grok box'},
  ];
  function liveMachineRow(r, now) {
    if(r.id!=='macbook'||!macbook||!(Date.parse(macbook.at)>Date.parse(r.seen||0))) return r;
    const why=Array.isArray(macbook.why)?macbook.why.join('; '):(macbook.why||'');
    const now2=(r.now||[]).length||!macbook.job?r.now:[{id:macbook.job,title:'',agent:'macbook'}];
    return {...r,state:macbook.state||r.state,why,seen:macbook.at,agents:macbook.agents||r.agents,now:now2};
  }
  // Four compact traffic-light chips: "1 on · 41 done" / "Idle · 0 done" (Ben, 6 Nov ~23:05).
  function machinesCard(b, now) {
    const m=b.machines;
    const byId=Object.fromEntries(((m&&m.machines)||[]).map(r=>[r.id, liveMachineRow(r, now)]));
    const chips=MACHINE_ORDER.map(meta=>{
      const r=byId[meta.id]||{id:meta.id, name:meta.name, now:[], done24:0, state:''};
      const t=machineTraffic(r);
      const working=t.count>0?`${t.count} on`:`${t.word}`;
      const caption=`${working} · ${r.done24||0} done`;
      return `<a class="ov-card mc-chip light-${t.light}" href="#agents" aria-label="${esc(meta.name)}: ${t.word}">
        <i class="mc-light" aria-hidden="true"></i>
        <b class="mc-short">${esc(meta.short)}</b>
        <span class="mc-chip-state">${esc(caption)}</span>
      </a>`;
    }).join('');
    return `<section class="overview-machines" aria-label="Machines"><div class="ov-section-head"><h2>Machines</h2><span class="ov-count">${MACHINE_ORDER.length} total</span></div><div class="mc-row">${chips}</div></section>`;
  }
  function last24Section(b) {
    const p=b.progress24h; if(!p) return '';
    return `<section class="overview-p24 overview-last24" aria-label="Last 24 hours"><div class="ov-section-head"><h2>Last 24 hours</h2></div>${p24Glance(p, p24WorkingFilms(b))}</section>`;
  }
  // First day (Ben, 10 Nov 2026: "learn from our failures ... do a scan or an audit, maybe 5-6 hours after the short
  // goes live"). scripts/launch_check.py makes the check and judges it; tracker.firstDay carries each verdict here.
  // The Overview shows the videos of the last three days, closed; #firstday lists the last two weeks.
  const FIRST_DAY_TONE = { fault: "red", behind: "amber", ahead: "green" };
  const FIRST_DAY_RECENT_H = 72, FIRST_DAY_HOME_ROWS = 3;
  const AGENT_NAMES = Object.assign({ claudecode: "Claude Code" }, AGENTS);
  const firstDayRows = b => (((b || {}).tracker || {}).firstDay || []).filter(r => r && r.id);
  const londonWhen = iso => { const at = Date.parse(iso || ""); if (!at) return "";
    return new Date(at).toLocaleString("en-GB", { timeZone: "Europe/London", weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }).replace(",", ""); };
  function firstDayNext(r) {
    const n = r.next; if (!n) return "";
    const age = n.hours >= 48 ? `${Math.round(n.hours / 24)}-day` : `${n.hours}-hour`;
    return n.due ? `The ${age} check is due now` : `Next check ${londonWhen(n.at)}`;
  }
  function firstDayCard(r, b, open) {
    const tone = FIRST_DAY_TONE[r.level] || "";
    const kindText = `${r.format === "short" ? "Short" : "Long"} · ${chInfo(r.channel).short || r.channel} · live ${londonWhen(r.wentLive)}`;
    const next = firstDayNext(r);
    const video = ((((b || {}).tracker || {}).videos) || []).find(v => (v.youtube || {}).videoId === r.id);
    const list = items => `<ul>${items.map(x => `<li>${esc(x)}</li>`).join("")}</ul>`;
    const done = (r.done || []).map(n => `<li><b>${esc(londonWhen(n.at))}${n.by ? " · " + esc(AGENT_NAMES[n.by] || n.by) : ""}</b> ${esc(n.text)}</li>`).join("");
    const weak = r.level === "fault" || r.level === "behind";
    const advice = [...(r.now || []), ...(r.carry || [])];
    const links = [video ? `<a class="btn" href="${detailLink(video)}">Open the video's page</a>` : "",
      `<a class="btn" href="https://youtu.be/${encodeURIComponent(r.id)}" target="_blank" rel="noopener">Open on YouTube</a>`].filter(Boolean).join("");
    const body = r.level ? `
        ${r.stageText ? `<p class="fd-lead">${esc(r.stageText)}.</p>` : ""}
        <h3>The numbers at ${esc(r.hours)} h</h3><p>${esc(r.figures)}</p>${(r.why || []).length > 1 ? list(r.why.slice(1)) : ""}
        ${(r.differences || []).length ? `<h3>What is different about this one</h3>${list(r.differences)}` : ""}
        <h3>What we did</h3>${done ? `<ul>${done}</ul>` : `<p>${weak ? "Nothing has been done about it yet." : "Nothing needed doing."}</p>`}
        ${advice.length ? `<details class="technical" data-disclosure="first-${esc(r.id)}-advice"><summary>What the check advises</summary><div class="technical-body">${list(advice)}</div></details>` : ""}`
      : `<p>${esc(r.next && r.next.due ? "The numbers are being read from YouTube Studio now." : "It is too soon to read the numbers. The check reads YouTube Studio a few hours after the video goes live.")}</p>`;
    // The video's own page shows the card open; it keeps its own open/closed memory so a closed card on the Overview
    // does not close it there.
    return `<details class="ov-card fd-card" data-disclosure="first-${esc(r.id)}${open ? "-page" : ""}"${open ? " open" : ""}>
      <summary><span class="fd-top"><span class="tag ${tone}">${esc(r.word || "Not checked yet")}</span><span class="fd-kind">${esc(kindText)}</span></span>
        <b class="fd-title">${esc(r.title)}</b>
        ${r.summary ? `<span class="fd-line">${esc(r.summary)}</span>` : ""}
        ${next ? `<span class="fd-line fd-next">${esc(next)}</span>` : ""}</summary>
      <div class="fd-body">${body}<div class="btns">${links}</div></div></details>`;
  }
  function firstDaySection(b, now) {
    const rows = firstDayRows(b);
    const recent = rows.filter(r => r.next || now - Date.parse(r.wentLive || "") <= FIRST_DAY_RECENT_H * 36e5).slice(0, FIRST_DAY_HOME_ROWS);
    if (!recent.length) return "";
    const more = rows.length > recent.length ? `<a class="more" href="#firstday">All ${rows.length} ›</a>` : "";
    return `<section class="overview-first" aria-label="First day"><div class="ov-section-head"><h2>First day</h2>${more || `<span class="ov-count">how each new video started</span>`}</div>
      <div class="ov-stack">${recent.map(r => firstDayCard(r, b)).join("")}</div></section>`;
  }
  function firstDayPage(b) {
    const rows = firstDayRows(b);
    return `<header class="top"><a class="more back" href="#overview">‹ Back to Overview</a></header>
      <div class="overview-home"><header class="overview-header"><div><h1>First day</h1><p>How each video started in its first hours, the last two weeks. Read from YouTube Studio 6 hours after going live; a long again at 2 days.</p></div></header>
      <div class="ov-stack">${rows.map(r => firstDayCard(r, b)).join("") || empty("No video has been checked yet.")}</div></div>`;
  }
  // Channels (Ben, 10 Nov 2026: "is there a small part on the dashboard we can show what repos are plugged in ...
  // and the ability that we can just add another repo if we want, for example a brand new channel"). The facts come
  // from board.channels (scripts/channel_cards.py: each channel's own settings and the answer of channel_check.py).
  // Films in production and the last video live are counted here, from the same list as the Producing number.
  // The page changes nothing: creating a repo, the YouTube sign-in and the voice are Ben's.
  // Green: the studio is running it. Amber: it passes the check but has no repo yet, so it is still being set up.
  // Red: the check says the studio cannot run it. What is left to tidy is on the card, not in the light: it is the
  // studio's housekeeping, not something wrong with the channel (and not something for Ben to do).
  function channelLight(c) {
    if (c.prelaunch) return ["amber", "Getting ready: YouTube not connected yet"];
    if (c.ready === false) return ["red", "not ready"];
    if (c.ready === true) return c.repo === "" ? ["amber", "being set up"] : ["green", "running"];
    return ["", c.here === false ? "not checked here" : "plugged in"];
  }
  function channelFacts(b, c) {
    const vs = uniqueVideos((((b || {}).tracker || {}).videos) || []).filter(v => v.channel === c.label);
    const live = vs.filter(v => (v.youtube || {}).state === "live" && Date.parse((v.youtube || {}).publishAt || ""))
      .sort((x, y) => Date.parse(y.youtube.publishAt) - Date.parse(x.youtube.publishAt))[0];
    return { producing: producingVideos(vs).length, live };
  }
  const ADD_CHANNEL_STEPS = [
    ["You", "Tell Claude the channel's name and what it is about."],
    ["Claude", "Makes the channel's folder from the template and fills in its settings."],
    ["You", "Create its YouTube channel, sign in to its YouTube Studio on the Mini, and choose its voice. Its files can stay in the studio."],
    ["Claude", "Checks that the studio can run it, then plugs it in. It then shows on this page."],
    ["Claude", "Writes the channel's own rules with you before its first script."]];
  const channelsOf = b => ((b || {}).channels || []).length ? b.channels : channelList();
  function channelsSection(b) {
    const list = channelsOf(b);
    if (!list.length) return "";
    return `<section class="overview-channels" aria-label="Channels"><div class="ov-section-head"><h2>Channels</h2><a class="more" href="#channels">Details, and adding one ›</a></div>
      <div class="ch-chips">${list.map(c => { const [tone, text] = channelLight(c);
        return `<a class="ch-chip" href="#channels"><b>${esc(c.name)}</b><span class="tag ${tone}">${esc(text)}</span></a>`; }).join("")}</div></section>`;
  }
  function channelCard(b, c) {
    const [tone, text] = channelLight(c), f = channelFacts(b, c);
    const row = (k, v) => v ? `<div><dt>${esc(k)}</dt><dd>${v}</dd></div>` : "";
    const list = items => `<ul>${items.map(x => `<li>${esc(x)}</li>`).join("")}</ul>`;
    const handle = c.prelaunch ? "YouTube not connected yet" : /^@[\w.-]+$/.test(c.handle || "") ? `<a href="https://www.youtube.com/${esc(c.handle)}" target="_blank" rel="noopener">${esc(c.handle)}</a>` : esc(c.handle || "");
    const repo = /^[\w.-]+\/[\w.-]+$/.test(c.repo || "") ? `<a href="https://github.com/${esc(c.repo)}" target="_blank" rel="noopener">${esc(c.repo)}</a>` : (c.repo === "" ? "Its files live in the studio. No separate GitHub repo is needed." : "");
    const lead = c.ready === true ? "The studio can run this channel." : c.ready === false ? "The studio cannot run this channel yet."
      : c.here === false ? "The machine that publishes this board does not hold this channel's files, so it was not checked." : "";
    const rules = c.rules === true ? "Its own rules, on top of the studio's." : c.rules === false ? "The studio's rules only. Its own rules file is still to write." : "";
    const live = f.live ? `${esc(f.live.title || "")} <span class="ch-when">${esc(londonWhen(f.live.youtube.publishAt))}</span>` : "";
    const must = c.must || [], todo = c.todo || [];
    return `<article class="ov-card ch-card"><header class="ch-head"><h2>${esc(c.name)}</h2><span class="tag ${tone}">${esc(text)}</span></header>
      ${lead ? `<p class="ch-lead">${esc(lead)}</p>` : ""}
      <dl class="job-facts ch-facts">${row("On YouTube", handle)}${row("Its files", repo)}${row("In production", `${f.producing} film${f.producing === 1 ? "" : "s"} now`)}${
        row("Workload", Number.isFinite(c.wip) ? `Up to ${esc(c.wip)} films in work at a time` : "")}${row("Last live", live)}${row("Rules", esc(rules))}</dl>
      ${must.length ? `<h3>What stops the studio running it</h3>${list(must)}` : ""}
      ${todo.length ? `<details class="technical" data-disclosure="channel-${esc(c.slug)}-todo"><summary>Housekeeping left · ${todo.length}</summary><div class="technical-body">${list(todo)}</div></details>` : ""}</article>`;
  }
  function scorecardSection(b, full = false) {
    const card = (b || {}).monthlyScorecard;
    if (!card) return "";
    const fields = [["subscribers", "New subscribers (net)"], ["longHours", "Public-long hours (estimate)"],
      ["shortViews", "Shorts views"], ["subsPer1000", "Subscribers / 1,000 all views"],
      ["subsPer1000ShortViews", "Subscribers / 1,000 Shorts views (proxy)"], ["longs", "Longs published"],
      ["shorts", "Shorts published"], ["films", "All films published"], ["returnPerFilm", "Return per film"],
      ["medianLong", "Typical long views"], ["medianShort", "Typical Short views"]];
    const value = m => m && Number.isFinite(m.value) ? m.value.toLocaleString("en-GB", {maximumFractionDigits: 2}) : "U";
    const figures = r => fields.map(([key, label]) => {
      const a = (r.current || {})[key], z = (r.previous || {})[key];
      const why = m => m && (m.reason || m.source) || "Figure unavailable";
      return `<tr><th scope="row">${esc(label)}</th><td title="${esc(why(a))}">${esc(value(a))}</td><td title="${esc(why(z))}">${esc(value(z))}</td></tr>`;
    }).join("");
    const rows = (card.channels || []).map(r => {
      const tests = (r.tests || []).map(t => `<li>${esc(t.film)} · day ${esc(t.day)} of ${esc(t.days)} · ${t.views == null ? "U: views not linked yet" : esc(t.views) + " views"} · keep ≥${esc(t.keep)}, drop &lt;${esc(t.drop)} · read ends ${esc(londonWhen(t.finishes))}</li>`).join("");
      const table = `<div style="overflow-x:auto"><table class="scorecard-table"><caption>${esc(card.month)} against ${esc(card.previousMonth)}</caption><thead><tr><th>Measure</th><th>${esc(card.month)}</th><th>${esc(card.previousMonth)}</th></tr></thead><tbody>${figures(r)}</tbody></table></div>`;
      const reasons = fields.flatMap(([k, label]) => ["current", "previous"].map(period => {
        const m = (r[period] || {})[k];
        return m && m.value == null ? `${label} (${(r[period] || {}).month || period}): ${m.reason || "unavailable"}` : "";
      })).filter(Boolean);
      const detail = table + (reasons.length ? `<ul class="meta">${reasons.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : "");
      return `<article class="ov-card"><h3>${esc(r.name)}</h3><p>Return per film: <b>${esc(value((r.current || {}).returnPerFilm))}</b> (previous ${esc(value((r.previous || {}).returnPerFilm))})</p><p>${esc(r.channelVerdict)}</p><p>${esc(r.shortsVerdict)}</p>${tests ? `<ul>${tests}</ul>` : ""}${full ? detail : `<details><summary>Monthly figures and coverage</summary>${detail}</details>`}</article>`;
    }).join("");
    return `<section aria-label="Monthly channel scorecard"><div class="ov-section-head"><h2>Monthly channel scorecard</h2>${full ? "" : '<a class="more" href="#channels">Full comparison ›</a>'}</div><p>Next review: ${esc(card.nextReview || "U")} · (${esc(card.month || "U")} against ${esc(card.previousMonth || "U")})</p><p>Return per film = (net new subscribers + estimated public-long hours) / films published.</p><div class="ov-stack">${rows}</div><p class="meta">${esc(card.note || "")}</p></section>`;
  }
  function channelsPage(b) {
    const list = channelsOf(b), room = (b || {}).channelRoom;
    const left = room && Number.isFinite(room.left) ? room.left : null;
    const roomLine = left === null ? "" : left > 0
      ? `Not yet. ${left} places in the studio's own code still assume the channels we have today${Number.isFinite(room.from) && room.from > left ? ` (down from ${room.from})` : ""}. That work is under way; a new channel's folder can be made ready in the meantime.`
      : "Yes. The studio's own code no longer assumes which channels it runs.";
    return `<header class="top"><a class="more back" href="#overview">‹ Back to Overview</a></header>
      <div class="overview-home"><header class="overview-header"><div><h1>Channels</h1><p>Each channel is its own set of films and rules. The studio does the work for every channel plugged in here.</p></div></header>
      ${scorecardSection(b, true)}
      <div class="ov-stack">${list.map(c => channelCard(b, c)).join("") || empty("No channel is plugged in.")}
        <article class="ov-card ch-card ch-add"><header class="ch-head"><h2>Add a channel</h2></header>
          <p class="ch-lead">Nothing on this page changes anything. Adding a channel starts with a message to Claude.</p>
          <ol class="ch-steps">${ADD_CHANNEL_STEPS.map(([who, what]) => `<li><b>${esc(who)}</b> ${esc(what)}</li>`).join("")}</ol>
          <p class="ch-note">A new channel starts small: two films in work at most, and its pictures are made only with credits already paid for.</p>
          ${roomLine ? `<h3>Is the studio ready for another one?</h3><p>${esc(roomLine)}</p>` : ""}</article></div>
      ${fieldOrderCard(b)}</div>`;
  }
  // The plan (Ben, 14 Nov 2026): one card above First day, and the page at #plan. The publish
  // writes board.plan; this only reads that block.
  function planList(b) {
    const block = (b || {}).plan || {};
    return Array.isArray(block.plans) ? block.plans.filter(Boolean) : [];
  }
  function planCard(plan) {
    const card = plan.card || {};
    const lines = [card.next, card.needs, card.score].filter(Boolean).map(line => `<span>${esc(line)}</span>`).join("");
    return `<a class="ov-card plan-card" href="#plan"><b>${esc(card.title || plan.title || "Plan")}</b>${lines}</a>`;
  }
  // One card for every plan, one line each (Ben, 30 Nov 2026: the board is "very busy"); the scores sit on #plan.
  function planRow(plan) {
    const card = plan.card || {};
    const bare = String(card.title || plan.title || "Plan").replace(/^Plan:\s*/i, "");
    const title = bare.charAt(0).toUpperCase() + bare.slice(1);
    return `<li><b>${esc(title)}</b>${card.next ? `<span>${esc(card.next)}</span>` : ""}${card.needs ? `<span class="amber">${esc(card.needs)}</span>` : ""}</li>`;
  }
  function planSection(b) {
    const plans = planList(b);
    if (!plans.length) return "";
    return `<section class="overview-plan" aria-label="Plan"><a class="ov-card plan-card plan-list" href="#plan"><div class="ov-section-head"><h2>Plans</h2><span class="more">All ›</span></div><ul role="list">${plans.map(planRow).join("")}</ul></a></section>`;
  }
  function planPage(b) {
    const plans = planList(b);
    const back = `<header class="top"><a class="more back" href="#overview">‹ Back to Overview</a></header>`;
    if (!plans.length) return back + empty("The plan is not on the board yet.");
    const updated = londonWhen(((b || {}).plan || {}).updatedAt);
    const tone = {Keep: "green", "One more": "amber", "Drop or change": "red"};
    const fact = (label, value) => `<div><dt>${esc(label)}</dt><dd>${esc(value || "no figure yet")}</dd></div>`;
    const one = plan => {
      const why = (plan.why || []).map(line => `<li>${esc(line)}</li>`).join("");
      const steps = (plan.steps || []).map(step => {
        const href = step.videoKey ? `#v=${encodeURIComponent(step.videoKey)}` : "";
        const stand = step.needsYou && href ? `<a href="${href}">${esc(step.stand)}</a>` : esc(step.stand || "");
        const jobs = (step.jobs || []).length ? `<p class="meta">${esc((step.jobs || []).join(" · "))}</p>` : "";
        return `<article class="ov-card plan-step"><b>${esc(step.name)}</b><p>${esc(step.what || "")}</p><p class="plan-when">${esc(step.when || "No date yet")}</p><p class="plan-stand">${stand}</p>${jobs}</article>`;
      }).join("");
      const results = (plan.results || []).map(row => {
        const until = row.verdict === "reading on" && row.until ? ` · ${esc(row.until)}` : "";
        return `<article class="ov-card plan-result"><b>${esc(row.name)}</b><p>${esc(row.daysText || "")}</p><p class="plan-verdict"><span class="tag ${tone[row.verdict] || ""}">${esc(row.verdict || "")}</span>${until}</p><dl class="plan-facts">${fact("Views", row.views)}${fact("Showings", row.showings)}${fact("Click rate", row.clickRate)}${fact("Average share watched", row.share)}</dl></article>`;
      }).join("");
      const base = plan.baseline || {};
      const decisions = (plan.decisions || []).map(row => `<li><b>${esc(row.at || "")}${row.by ? " · " + esc(row.by) : ""}</b> ${esc(row.text || "")}</li>`).join("");
      return `<article class="plan-block"><header class="overview-header"><div><h1>${esc(plan.title || "Plan")}</h1><p>${esc(plan.goal || "")}</p></div></header>
        <section aria-label="Why"><h2>Why</h2><ul>${why}</ul></section>
        <section aria-label="What we're doing and when"><h2>What we're doing and when</h2><div class="ov-stack">${steps}</div></section>
        <section aria-label="How it's doing"><h2>How it's doing</h2><div class="ov-stack">${results}<article class="ov-card plan-base"><p>${esc(base.best || "")}</p><p>${esc(base.showings || "")}</p></article></div></section>
        <section aria-label="Decisions"><h2>Decisions</h2><ul class="plan-decisions">${decisions}</ul></section></article>`;
    };
    return `${back}<div class="overview-home">${plans.map(one).join("")}${updated ? `<p class="meta">Last updated ${esc(updated)}</p>` : ""}</div>`;
  }
  // Cleaner dashboard (Ben, 6 Nov ~23:05): Header → stats → Needs attention → Machines →
  // Active jobs → Working on now → Last 24h → Totals. No Agents / Next live / feature card.
  // First day sits under Needs attention (10 Nov): it is the one card about how the videos themselves are doing.
  // The plan card sits above First day (14 Nov).
  function fieldOrderCard(b) {
    const d=b.fieldOrder;
    if(!d) return '';
    const value=x=>x==null?'pending':Number(x).toLocaleString('en-GB',{maximumFractionDigits:1});
    // Each figure says where it came from and when: a dated Studio read is fresher than the API's lagged days.
    const when=x=>/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}/.test(x)?`${x.slice(0,10)} ${x.slice(11,16)} UTC`:x;
    const from=t=>t.asOf?` (${t.source?`${esc(t.source)}, `:''}${esc(when(t.asOf))})`:'';
    const targets=(d.targets||[]).map(t=>`<li>${esc(t.name)}: <b>${value(t.current)} / ${value(t.target)}</b>${from(t)} · at the last 7-day pace: ${esc(t.eta||'not enough growth data')}</li>`).join('');
    const films=(d.films||[]).map(f=>`<li>${esc(f.title)} (${esc(f.window)}): CTR ${value(f.ctr)}% (median ${value(f.medianCtr)}%); average duration ${value(f.metrics?.averageViewDuration)}s (median ${value(f.medianAvgSeconds)}s); average viewed ${value(f.viewed)}% (median ${value(f.medianViewed)}%). ${esc((f.flags||[]).join(' '))}</li>`).join('');
    return `<section class="overview-p24" aria-label="Field Order History monetisation"><div class="ov-section-head"><h2>Field Order History · monetisation</h2></div><p>Goal: the first partner step (500 subscribers and 3,000 hours in a year) · ${esc(d.deadline||'no date set')} · data through ${esc(d.through||'pending')}</p><ul>${targets||'<li>Subscribers: pending / 500</li><li>Watch hours: pending / 3,000</li>'}</ul><p>Qualified public hours from Studio Earn: ${value(d.eligibleWatchHours)} · read ${esc(d.studioReadAt||'pending')}</p><p>${esc(d.note||'')}</p><details><summary>Films against the channel median</summary><ul>${films||'<li>No film reads yet.</li>'}</ul></details></section>`;
  }

  // Ben, 22 Dec 2026: "clean up the board ... anything that's not used much, minimise it". Home shows the main channel's
  // goals, the next films with their two scores, and how the newest videos started. The rest folds away, still one tap off.
  const plansHint = b => {
    const needs = planList(b).map(p => (p.card || {}).needs).filter(Boolean);
    return needs.length ? needs.join(" · ") : "every plan, each channel's month and the channel list";
  };
  function homeFold(id, title, hint, body) {
    if (!String(body || "").trim()) return "";
    return `<details class="home-fold" data-disclosure="home-${id}"><summary><b>${esc(title)}</b><span>${esc(hint)}</span></summary>${body}</details>`;
  }

  // Field Order History is the main channel (Ben, 22 Dec 2026). Its two goals, from the channel's own dated reads.
  function mainChannelCard(b) {
    const d = b.fieldOrder;
    if (!d) return "";
    const seen = new Set();
    const goals = (d.targets || []).filter(x => x && x.name && !seen.has(x.name) && seen.add(x.name)).map(x => {
      const pct = x.current != null && x.target ? Math.min(100, 100 * x.current / x.target) : 0;
      const n = v => v == null ? "?" : Math.round(v).toLocaleString("en-GB");
      return `<div class="goal"><p><span>${esc(String(x.name).replace(/^Public watch hours.*$/, "Watch hours"))}</span><b>${esc(n(x.current))} of ${esc(n(x.target))}</b></p><i aria-hidden="true"><u style="width:${pct.toFixed(1)}%"></u></i></div>`;
    }).join("");
    if (!goals) return "";
    const at = ((d.targets || [])[0] || {}).asOf;
    return `<section class="overview-main" aria-label="Main channel"><div class="ov-section-head"><h2>${esc(d.name || "Field Order History")}</h2><span class="ov-count">main channel</span></div>
      <div class="ov-card">${goals}${at ? `<p class="meta">Read ${esc(scoreDate(at))}. Watch hours count all viewing, so the figure YouTube accepts is lower.</p>` : ""}</div></section>`;
  }

  // The next films out on every channel, with both scores (Ben, 22 Dec 2026).
  const NEXT_FILMS = 5;
  function nextFilmsCard(b) {
    const items = ((b.scorecard || {}).items || []).filter(it => it.stage === "upcoming" && it.air).sort((x, y) => String(x.air).localeCompare(String(y.air))).slice(0, NEXT_FILMS);
    if (!items.length) return "";
    const pill = (label, total, ok) => `<span class="tag ${ok == null ? "" : ok ? "green" : "amber"}">${label} ${total != null ? esc(total) : "?"}/10</span>`;
    const row = it => {
      const f = it.filmScore;
      const scores = f && !f.calm ? pill("Topic", (it.firstScore || {}).total, firstScoreOk(it)) + pill("Film", f.total, f.ready) : `<span class="tag">${f && f.calm ? "Sleep film" : "Not marked yet"}</span>`;
      return `<li><div><b>${esc(it.title)}</b><span>${esc(scoreDate(it.air))} · ${esc(it.channelName)}</span></div><div class="flags">${scores}</div></li>`;
    };
    return `<section class="overview-next" aria-label="Next films"><a class="ov-card plan-card plan-list" href="#topics"><div class="ov-section-head"><h2>Next films</h2><span class="more">Scores ›</span></div><ul role="list">${items.map(row).join("")}</ul></a></section>`;
  }

  function overview(b, now) {
    const s=overviewModel(b,now);
    return `<div class="overview-home"><header class="overview-header"><div><h1>Studio</h1><p>${esc(channelList().map(c => c.name).join(" · "))}</p></div><a class="operation-status ${s.status.tone}" href="#agents" aria-label="Studio status: ${s.status.text}. Open Agents"><i aria-hidden="true"></i>${s.status.text}</a></header>
      <div class="seg" aria-label="Studio video counts"><a href="#review"><b>${s.ready.length}</b><span>To review</span></a><a href="#videos&view=producing"><b>${s.producing.length}</b><span>Producing</span></a><a href="#schedule&view=week"><b>${s.week.length}</b><span>This week</span></a></div>
      ${checksStaleBanner(b)}
      ${needsAttentionBanner(b)}
      ${stuckSection(b, now)}
      ${mainChannelCard(b)}
      ${nextFilmsCard(b)}
      ${firstDaySection(b,now)}
      ${homeFold("studio", "The studio at work", "machines, jobs and the last 24 hours", machinesCard(b,now) + activityCard(b,now) + workingOnNow(b) + last24Section(b))}
      ${homeFold("plans", "Plans and monthly figures", plansHint(b), planSection(b) + scorecardSection(b) + channelsSection(b))}</div>`;
  }

  // Nine exclusive Videos swim lanes (Ben, 7 Nov 2026). Only UAT needs Ben; UAT OK → Passed, notes → In progress.
  function videoGroups(vs) {
    const g = Object.fromEntries(VIDEO_LANE_ORDER.map(id => [id, []]));
    for (const v of vs) {
      const lane = videoLane(v);
      if (lane && g[lane]) g[lane].push(v);
    }
    return g;
  }

  function videos(b) {
    const vs = (routeView()==='producing' ? producingVideos(((b.tracker||{}).videos)||[]) : uniqueVideos(((b.tracker||{}).videos)||[])).filter(v =>
      (filterCh === "all" || v.channel === filterCh) && (filterType === "all" || v.type === filterType));
    const g = videoGroups(vs);
    for (const key of Object.keys(g)) g[key] = sortVideos(g[key], videoSort, Date.now());
    // Studio-only jobs (no video card) still count under In progress, matching Overview.
    const studio = routeView()!=='producing' && filterType === "all" ? studioJobs(b).filter(j => filterCh === "all" || (j.repo || "owb") === filterCh.toLowerCase()) : [];
    g.progress.extra = studio.length;
    // Nine equal count chips in locked order (3×3). No "All" tile — tap the active lane again to clear.
    const segs = VIDEO_LANE_CHIPS
      .map(([id, label]) => {
        const n = g[id].length + (g[id].extra || 0);
        return `<button type="button" data-seg="${id}" class="${seg === id ? "on" : ""}" aria-pressed="${seg === id ? "true" : "false"}"><b>${n}</b><span>${esc(label)}</span></button>`;
      }).join("");
    const chs = channelList();
    const chips = [["ch", "all", chs.length === 2 ? "Both" : "All"], ...chs.map(c => ["ch", c.label, c.short || c.label]),
                   ["ty", "long", "Longs"], ["ty", "short", "Shorts"]]
      .map(([k, val, label]) => `<button type="button" data-f="${k}" data-v="${val}" class="${(k === "ch" ? filterCh : filterType) === val ? "on" : ""}">${label}</button>`).join("");
    const list = (items, limit) => items.slice(0, limit).map(v => videoProductionRow(v, Date.now(), b)).join("")
      + (items.length > limit ? `<p class="meta">${items.length - limit} more: pick Orbit or HOS, Longs or Shorts to narrow the list.</p>` : "");
    // A batch job on several videos: the first card carries the job, the others say whose job they share.
    const jobList = items => jobGroups(items).map(([first, ...rest]) => videoProductionRow(first, Date.now(), b)
      + rest.map(v => videoProductionRow(v, Date.now(), b)).join('')).join('');
    // In progress: claimed/working-now first, then waiting — never bury live work under UAT sort (Ben, 7 Nov 2026).
    const progressBody = (items) => {
      const { working, waiting } = partitionProgressVideos(items);
      const workingN = working.length + studio.length;
      const parts = [];
      if (workingN) {
        parts.push(`<h3 class="lane-sub">Working now <span class="n">${workingN}</span></h3>`);
        parts.push(jobList(working));
        parts.push(studio.map(jobCard).join(""));
      }
      if (waiting.length) {
        parts.push(`<h3 class="lane-sub">Waiting <span class="n">${waiting.length}</span></h3>`);
        parts.push(`<p class="meta lane-sub-blurb">Nobody is working on these right now: queued for an agent, or waiting for a step.</p>`);
        parts.push(jobList(waiting));
      }
      return parts.join("") || empty("Nothing in progress.");
    };
    const show = id => routeView()==='producing' || seg === "all" || seg === id;
    const limitFor = id => (seg === id ? 60 : (id === "todo" || id === "progress" || id === "qa" || id === "uat" || id === "passed" ? 30 : 10));
    const laneSection = (id) => {
      if (!show(id)) return "";
      // Producing view hides YouTube / backlog noise.
      if (routeView() === "producing" && ["backlog", "scheduled", "live", "postlive", "uat"].includes(id)) return "";
      const copy = VIDEO_LANE_COPY[id] || { title: id, blurb: "" };
      const items = g[id] || [];
      const count = items.length + (items.extra || 0);
      const blurb = items.length || (id === "progress" && studio.length) ? `<p class="meta">${esc(copy.blurb)}</p>` : "";
      let body = "";
      if (id === "progress") body = progressBody(items);
      else if (id === "uat") body = (items.map(v => `<div class="rcard">${row(v, `<span class="tag amber">Needs your review</span>`, uatLink(v))}<a class="btn watch" href="${uatLink(v)}">▶ Watch & review ${esc((v.watch || {}).version || v.version || "")}</a></div>`).join("")) || empty("Nothing waiting for your watch.");
      else body = list(items, limitFor(id)) || empty(id === "backlog" ? "Backlog is empty." : "Nothing here.");
      // Collapsible lane sections (open when selected or when viewing all).
      const open = seg === "all" || seg === id ? " open" : "";
      return `<details class="lane-fold"${open}><summary>${esc(copy.title)} <span class="n">${count}</span></summary>${blurb}${body}</details>`;
    };
    return `<header class="top"><h1>Videos</h1></header>
      <p class="meta">Only UAT needs you. Pass a cut → Passed (ready to schedule). Leave notes → In progress for the agents.</p>
      ${checksStaleBanner(b)}
      ${routeView()==='producing'?`<p class="list-scope">Producing · ${vs.length} unique videos <a href="#videos">Show all</a></p>`:''}
      <div class="seg">${segs}</div><div class="chips">${chips}</div>
      <label class="sort-control">Sort videos<select id="video-sort"><option value="uat" ${videoSort==='uat'?'selected':''}>Nearest credible UAT</option><option value="updated" ${videoSort==='updated'?'selected':''}>Recently updated</option><option value="stage" ${videoSort==='stage'?'selected':''}>Production stage</option><option value="blocked" ${videoSort==='blocked'?'selected':''}>Waiting first</option></select></label>
      ${VIDEO_LANE_ORDER.map(laneSection).join("")}`;
  }

  // One video, in the hub: where it is, who is on it, what is left, your notes, and its links.
  // Ben, 5 Nov 2026: "the work block is telling me it's a hard stop ... it should not be blocked, we have all the tools".
  // A held job is waiting for something specific, so the page says what, never "Blocked".
  function waitWord(j) {
    const h=(j&&j.hold)||{}, t=String(h.type||''), r=String((j&&j.result)||'')+' '+String(h.condition||'');
    if (j && j.awaits_ben) return 'Waiting for Ben';
    if (t==='public') return 'Starts when the film goes public';
    if (t==='date') return 'Scheduled';
    if (t==='test') return 'Waiting for a YouTube test';
    if (t==='credits') return 'Waiting for credits';
    if (/parked for Chief|Chief review|for Chief/i.test(r) || (j&&j.kind==='chief')) return 'Waiting for review';
    if (t==='dependency' || (j&&j.after)) return 'Waiting for an earlier job';
    return 'Waiting';
  }
  const JOB_WORD = { claimed: ["green", "Working"], open: ["", "Queued"], blocked: ["amber", "Waiting"], done: ["", "Done"] };
  function detail(b, key) {
    const v = ((((b.tracker || {}).videos) || []).find(x => x.key === key));
    const back = `<header class="top"><a class="more back" href="#videos">‹ Back to Videos</a></header>`;
    if (!v) return back + empty("That video isn't on the board any more.");
    const yt = v.youtube || {}, w = v.watch || {};
    const links = [
      forBen([v]).length ? `<a class="btn primary" href="${uatLink(v)}">▶ Watch & review</a>` : w.url ? `<a class="btn" href="${esc(w.url)}" target="_blank" rel="noopener">▶ Watch ${esc(w.version || v.version || "")}</a>` : "",
      yt.url ? `<a class="btn" href="${esc(yt.url)}" target="_blank" rel="noopener">Open on YouTube</a>` : "",
    ].filter(Boolean);
    const jobs = [...new Map((v.jobs || []).map(j=>[j.id,j])).values()].sort((a, b) => ["claimed", "open", "blocked", "done"].indexOf(a.status) - ["claimed", "open", "blocked", "done"].indexOf(b.status));
    const jobRows = jobs.map(j => { const [tone, w0] = JOB_WORD[j.status] || ["", j.status]; const word = j.status === "blocked" ? waitWord(j) : w0;
      const why = j.status === "blocked" ? (j.hold && j.hold.condition) || j.result : j.status === "open" && forecastLine(b, j) || j.remaining_action;
      return `<div class="job"><div class="job-top"><span class="tag ${tone}">${word}</span><b>${esc(clip(j.title || j.id, 90))}</b></div>
        <span class="meta">${esc(j.id)}${j.by ? " · " + esc(AGENTS[j.by] || j.by) : ""}${why ? " · " + esc(clip(why, 160)) : ""}</span>
        ${j.status === "claimed" ? (j.progress && j.progress.of > 0 ? bar(j.progress, etaText(etaOf(j, Date.now()))) : `<span class="meta">${esc(etaText(etaOf(j, Date.now())))}</span>`) : ""}</div>`; }).join("");
    const notes = (v.notes || []).map(n => `<li class="${n.done ? "done" : ""}">${n.t ? `<b>${esc(n.t)}</b> ` : ""}${esc(n.text)}</li>`).join("");
    const flags = benFlags(v).map(f => `<span class="tag amber">⚠ ${esc(clip(f.text, 120))}</span>`).join("");
    const firstDay = yt.videoId && firstDayRows(b).find(r => r.id === yt.videoId);
    return `${back}<div class="video-heading">${thumb(v)}<div><h1 class="uat-title">${esc(v.title)}</h1>
      <p class="meta">${esc(chName(v.channel))} · ${kind(v)} ${esc(v.number || "")}${v.version ? " · " + esc(v.version) : ""} · ${esc(stage(v))}${v.airText ? " · " + (yt.state === "live" && yt.privacy === "public" ? "published " : "airs ") + esc(v.airText) : ""}</p>
      </div></div>
      ${links.length ? `<div class="btns">${links.join("")}</div>` : ""}
      ${firstDay ? `<div class="overview-home video-first"><section class="overview-first" aria-label="First day"><div class="ov-section-head"><h2>First day</h2></div>${firstDayCard(firstDay, null, true)}</section></div>` : ""}
      ${productionDetail(v, Date.now())}
      <details class="technical video-technical" data-disclosure="${esc(v.key)}-jobs"><summary>Agent work &amp; technical details <span>${jobs.length} jobs</span></summary><div class="technical-body">${v.line?`<p>${esc(v.line)}</p>`:''}${flags}${jobRows}${jobs.map(j=>technicalFields(j)).join('')}</div></details>
      ${notes ? section("Your notes", null, `<ul class="notes">${notes}</ul>`) : ""}`;
  }

  function watchStorageBanner(b) {
    const hold = ((b.briefs || {}).watchStorage || {});
    return hold.held ? `<p class="ov-card" role="status">${esc(hold.message || "Storage hold: new watch copies are paused. Existing videos still play.")}</p>` : "";
  }

  function review(b) {
    const vs = uniqueVideos(((b.tracker || {}).videos) || []);
    const needList = forBen(vs);
    const need = needList.map(v => `<div class="rcard">${row(v, `<span class="tag amber">Needs your review</span>`, uatLink(v))}
      <a class="btn watch" href="${uatLink(v)}">▶ Watch & review ${esc((v.watch || {}).version || v.version || "")}</a></div>`).join("");
    const checked = vs.map(v => (sent[v.checkId] || {}).key === v.key ? Object.assign({}, v, { check: sent[v.checkId] }) : v);
    const reviewed = checked.filter(v => v.check && v.check.at).sort((a, b) => Date.parse(b.check.at) - Date.parse(a.check.at));
    const done = reviewed.slice(0, 8)
      .map(v => row(v, `<span class="tag ${v.check.verdict === "ok" ? "green" : "amber"}">${v.check.verdict === "ok" ? "You OK'd" : "You asked for changes"} ${esc(v.check.version || "")}</span>`)).join("");
    // Two equal summary chips. Not filters — pending stays above; reviewed can collapse but starts open.
    const chips = `<div class="seg two" aria-label="Review counts"><div><b>${needList.length}</b><span>Needs your review</span></div><div><b>${reviewed.length}</b><span>Reviewed</span></div></div>`;
    return `<header class="top"><h1>Review</h1></header><p class="meta">Finished videos only. Everything else is the agents' job.</p>
      ${checksStaleBanner(b)}${watchStorageBanner(b)}
      ${chips}
      ${section("Needs your review", needList.length, need || empty("Nothing to watch right now. You'll get a message when there is."))}
      <details class="reviewed-fold" open><summary>Reviewed <span class="n">${reviewed.length}</span></summary>${done || empty("No reviews yet.")}</details>`;
  }

  // UAT screen (Ben, 28 Oct): the cut in a player, notes stamped with the playback time, Approve or Request changes.
  // Your notes go to the agents as the change list; they bring back the next version without you managing tasks.
  const stamp = sec => `${Math.floor(sec / 60)}:${String(Math.floor(sec % 60)).padStart(2, "0")}`;
  function uat(b, key) {
    const v = ((((b.tracker || {}).videos) || []).find(x => x.key === key));
    if (!v) return `<header class="top"><a class="more back" href="#review">‹ Review</a></header>${empty("That video isn't waiting for review any more.")}`;
    const w = v.watch || {}, inPage = w.url && /^https:\/\//.test(w.url) && w.kind === "stream";
    const player = inPage ? `<video id="uat-video" controls playsinline preload="metadata" src="${esc(w.url)}"></video>`
      : w.url ? `<a class="btn watch" href="${esc(w.url)}" target="_blank" rel="noopener">▶ Open ${esc(w.version || "the cut")} in ${esc(w.source || "Files")}</a><p class="meta">${/watch copy retired/.test(w.source || "") || w.kind === "youtube" ? "This film's phone copy was retired to save storage; open it here instead." : ((b.briefs || {}).watchStorage || {}).held ? "The phone copy is paused while the agents resolve the storage hold." : "The film will play here once its phone copy is ready, usually within half an hour."}</p>`
      : /watch copy retired/.test(w.source || "") ? `<p class="meta">This film's phone copy was retired to save storage; the cut is kept at ${esc(w.file || "its NAS folder")}.</p>`
      : empty("No file link yet. The agents will add it.");
    const actions = canTick(v) ? `<textarea id="uat-notes" rows="5" placeholder="Notes for the agents, one per line.&#10;0:38 text doesn't match the voice"></textarea>
        ${inPage ? '<div class="btns one"><button type="button" class="btn" data-stamp>+ Note at the current time</button></div>' : ""}
        <div class="btns"><button type="button" class="btn ok" data-ok="${esc(v.key)}">✓ Approve</button>
        <button type="button" class="btn chg" data-chg="${esc(v.key)}">Request changes</button></div>
        <p class="meta">Approve moves it to Passed (ready to schedule). Request changes sends your notes to In progress — agents pick them up; it does not stay in UAT.</p>`
      : `<p class="line">This Short is reviewed with its long film: your OK or changes there cover it.</p>`;
    return `<header class="top"><a class="more back" href="#review">‹ Review</a></header>
      <h1 class="uat-title">${esc(v.title)}</h1><p class="meta">${ch(v)} · ${kind(v)} · ${esc(w.version || v.version || "")}${v.airText ? " · airs " + esc(v.airText) : ""} · your watch</p>
      ${watchStorageBanner(b)}<div class="player">${player}</div>${pastNotesHtml(v)}${actions}`;
  }

  // Ben, 8 Nov 2026: a cut he sent back shows, under the player, what he flagged last time (and what the agents say
  // they changed), so he can check each fix as he watches. It sits above the notes box (10 Nov 2026): on a phone it
  // was below the box and both buttons, a full screen under the video it is about.
  function pastNotesHtml(v) {
    const rounds = (v.pastNotes || []).filter(r => (r.notes || []).length);
    const fixed = (v.fixedNotes || []).filter(Boolean);
    if (!rounds.length && !fixed.length) return "";
    const when = iso => { const t = Date.parse(iso || ""); return isNaN(t) ? "" : new Date(t).toLocaleDateString("en-GB", {day: "numeric", month: "short", timeZone: "Europe/London"}); };
    const list = rounds.map(r => `<p class="meta">On ${esc(r.version || "the last cut")}${when(r.at) ? " (" + esc(when(r.at)) + ")" : ""} you asked for:</p>
      <ul class="past-notes">${r.notes.map(n => `<li>${n.t ? `<b>${esc(n.t)}</b> ` : ""}${esc(n.text)}</li>`).join("")}</ul>`).join("");
    const did = fixed.length ? `<p class="meta">What the agents changed:</p><ul class="past-notes">${fixed.map(f => `<li>${esc(f)}</li>`).join("")}</ul>` : "";
    // A first-time cut can still say what the agents changed (a re-cut Ben has not seen): that is not "last time".
    const head = rounds.length ? "What you flagged last time" : "What changed in this cut";
    return `<section class="past-problems" aria-label="${head}"><h2>${head}</h2>${list}${did}</section>`;
  }

  // Green only for real work (a claimed job, or the Chief coordinating on a fresh relay check); amber for online but
  // idle, or a stale check-in; red for out of usage or failing (Ben, 28 Oct: a green light must mean something).
  // The MacBook says why it is or isn't working; silence for 40 min means asleep, lid closed, off or not set up.
  function macbookState(mb, now) {
    if (!mb || !mb.at) return ["amber", "No report", "no status from the MacBook yet: asleep, lid closed, off, or its worker not running"];
    const age = Math.round((now - Date.parse(mb.at)) / 6e4);
    if (age > 40) return ["amber", "Silent", `no report for ${age < 120 ? age + " min" : Math.round(age / 60) + " h"}: asleep, lid closed or off`];
    const why = (mb.why || []).join("; ");
    if (mb.state === "working") return ["green", "Working", `on ${mb.job}`];
    if (mb.state === "error") return ["red", "Error", why];
    if (mb.state === "idle") return ["amber", "Idle", why || "no MacBook job waiting"];
    return ["amber", "Waiting", why];
  }

  function agentLight(id, working, status, chiefNow) {
    if (status === "red") return ["red", "Out"];
    if (working) return ["green", "Working"];
    if (chiefNow) return ["green", "Coordinating"];
    return ["amber", "Idle"];
  }

  // ---- Jobs in plain words (Ben, 10 Nov 2026: "when I click into the job, it's completely jargon. I don't understand
  // any of it. If I click into a job, I just want to see what it's doing. For example, building a new scene, doing a
  // voiceover, double checking the data"). Every job on the board carries `plain` (scripts/jobs.py plain_summary, or
  // the line its author wrote with --plain). The job page and every job row lead with it. Job numbers, titles and the
  // agents' own notes stay, behind "Technical details".
  const JOB_KIND_PLAIN = { script: "Writing or fixing the script", facts: "Checking the facts are right", review: "Checking work before it moves on",
    vo: "Recording or checking the voice-over", image: "Making pictures", video: "Making video shots", thumb: "Making the thumbnail pictures",
    chart: "Making a chart or diagram", assembly: "Putting the video together", qa: "Checking the finished video for faults",
    listing: "Writing the title, description and tags", studio: "A YouTube Studio task (upload, schedule or settings)", chief: "A decision for the Chief" };
  const JOB_STATE = { claimed: ["green", "Working now"], open: ["", "In the queue"], blocked: ["amber", "Waiting"], done: ["green", "Finished"], cancelled: ["", "Cancelled"] };
  const boardJob = (b, id) => {
    if (!id) return undefined;
    const q = (b || {}).owb || {};
    const live = (q.jobs || []).find(x => x.id === id);
    if (live) return live;
    const state = (q.jobStates || {})[id];
    return state ? {...state, ...((q.done || []).find(x => x.id === id) || {})} : undefined;
  };
  const jobPlain = (b, j) => String((j && j.plain) || (boardJob(b, j && j.id) || {}).plain || JOB_KIND_PLAIN[(j && j.kind) || ""] || (j && j.title) || "A studio task").trim();
  const agentName = id => AGENT_NAMES[id] || id || "";
  const lowerFirst = text => text ? text.charAt(0).toLowerCase() + text.slice(1) : "";
  const noStop = text => String(text || "").replace(/[.\s]+$/, "");
  // Why a job that cannot run yet is waiting, in a sentence Ben can read without knowing any job number.
  function jobWaiting(b, j) {
    const h = j.hold && typeof j.hold === "object" ? j.hold : {}, t = String(h.type || ""), text = String(h.condition || "") + " " + String(j.result || "");
    const earlier = boardJob(b, j.after || j.waitsFor);
    const asksBen = Array.isArray(j.awaits_ben) ? j.awaits_ben.length > 0 : !!j.awaits_ben;  // an empty list is not a question
    if (asksBen || t === "ben" || (t === "input" && /\bBen'?s? (?:yes|OK|go-ahead|approval|decision|answer)\b/i.test(text))) return "It is waiting for you to watch it or say yes.";
    if (t === "public") return "It starts once the video is public on YouTube.";
    if (t === "date") return "It is waiting for a set date.";
    if (t === "test") return "It is waiting for a YouTube test of two thumbnails or titles to finish.";
    if (t === "credits") return "It is waiting for credits to refill.";
    if (t === "capability") return "It needs an agent that can do this kind of work (for example, listen to the sound), and none can right now.";
    if (earlier && LIVE(earlier)) return `It is waiting for an earlier job to finish: ${lowerFirst(noStop(jobPlain(b, earlier)))}.`;
    if (t === "dependency" || j.after) return "It is waiting for earlier work to finish.";
    if (/parked for Chief|Chief review|for (?:the )?Chief/i.test(text) || j.kind === "chief") return "It is waiting for the Chief to decide.";
    return "It is waiting for something it needs before it can go on.";
  }
  // Where a queued job stands: its place in line and when it should start, or which agent it is waiting for.
  function jobQueueLine(b, j) {
    const q = (b && b.queueForecast) || {}, f = (q.jobs || {})[j.id];
    if (f) return `Number ${f.pos} in line for ${agentName(f.agent)}${f.startAt ? ` · starts about ${qWhen(f.startAt)}` : ""}`;
    const m = /^waiting for ([\w-]+)(?::\s*(.*))?$/i.exec(String((q.noAgent || {})[j.id] || ""));
    if (m) return `Waiting for ${agentName(m[1])}${/out of credit|limit/i.test(m[2] || "") ? ", which is out of credit right now" : " to be free"}`;
    return "In the queue";
  }
  // The videos a job is for, as links to their pages; "" for a job about the studio itself.
  function jobVideos(b, j) {
    const ctx = activityVideoContext(b, j), videos = uniqueVideos((((b || {}).tracker || {}).videos) || []);
    return ctx.keys.slice(0, 3).map(key => { const v = videos.find(x => x.key === key);
      return v ? `<a class="job-video" href="${detailLink(v)}">${esc(v.title || key)} <span>${esc(chName(v.channel))} · ${kind(v)}</span></a>` : ""; }).filter(Boolean).join("");
  }
  // One line under a job's plain name in a list: who has it and how far, where it is in line, or what it waits for.
  function jobStateLine(b, j, now) {
    if (j.status === "claimed") { const p = recordedTaskProgress(j), e = taskEstimate(j, now);
      return `${agentName(j.by) || "An agent"} is working on it${p ? ` · step ${p.step} of ${p.of}` : ""}${e ? (e.over ? " · taking longer than usual" : ` · about ${durationText(e.min)} left`) : ""}`; }
    if (j.status === "blocked") return waitWord(j).replace("Waiting for Ben", "Waiting for you");
    return jobQueueLine(b, j);
  }
  function jobRow(b, j, now) {
    const [tone] = JOB_STATE[j.status] || [""], video = activityJobVideoLabel(b, j).replace(/^[A-Z]+ \d{3}(?: · )?/, "");
    return `<a class="row agent job-row" href="${jobRoute(j.id)}"><span class="dot ${tone}"></span><div class="body"><b>${esc(clip(jobPlain(b, j), 120))}</b>
      ${video ? `<span class="meta">${esc(clip(video, 80))}</span>` : ""}<span class="meta">${esc(jobStateLine(b, j, now))}</span></div><span class="chev">›</span></a>`;
  }
  // The page behind a job: what it is doing, for which video, who has it, how far, and why it waits. No job numbers
  // up top; the record as the agents wrote it is one tap away.
  function jobPage(b, id, now) {
    const j = boardJob(b, id);
    const back = `<header class="top"><a class="more back" href="#agents">‹ Back to Agents</a></header>`;
    if (!j) return back + empty("That job has finished, or is no longer in the queue.");
    const [tone, word] = JOB_STATE[j.status] || ["", "In the queue"], p = j.status === "claimed" ? recordedTaskProgress(j) : null;
    const e = j.status === "claimed" ? taskEstimate(j, now) : null, videos = jobVideos(b, j), h = j.hold && typeof j.hold === "object" ? j.hold : {};
    const fact = (label, value) => value ? `<div><dt>${esc(label)}</dt><dd>${value}</dd></div>` : "";
    const facts = [
      fact("For", videos || "The studio itself, not one video"),
      j.status === "claimed" ? fact("Who", `${esc(agentName(j.by) || "An agent")} is working on it now`) : "",
      j.status === "claimed" && j.claimedAt ? fact("Started", esc(londonWhen(j.claimedAt))) : "",
      p ? fact("How far", `Step ${p.step} of ${p.of}${e ? (e.over ? " · taking longer than usual" : ` · about ${esc(durationText(e.min))} left`) : ""}<div class="bar"><i style="width:${pct(p)}%"></i></div>`)
        : e ? fact("How long", e.over ? "Taking longer than usual" : `About ${esc(durationText(e.min))} left`) : "",
      !p && (j.progress || {}).of ? fact("How far", `Step ${+j.progress.step || 0} of ${+j.progress.of} done${j.status === "open" ? " · paused, waiting for an agent to pick it back up" : ""}`) : "",
      fact("Steps", planSteps(j)),
      j.status === "open" ? fact("When", esc(jobQueueLine(b, j))) : "",
      j.status === "blocked" ? fact("Waiting for", esc(jobWaiting(b, j))) : "",
      j.status === "blocked" && Date.parse(h.check_at || "") > now ? fact("We look again", esc(londonWhen(h.check_at))) : "",  // a date already past says nothing
      j.due ? fact("Due by", esc(londonWhen(j.due))) : "",
    ].join("");
    const note = [["Job", `${j.id} · ${j.title || ""}`], ["Next step, in the agent's words", j.remaining_action], ["Latest progress note", (j.progress || {}).note],
      ["Last entry", (j.last || {}).what], ["Waiting on, as recorded", h.condition], ["Result so far", j.result]]
      .filter(([, value]) => value).map(([label, value]) => `<p><b>${esc(label)}</b><br>${esc(value)}</p>`).join("");
    return `${back}<div class="job-page"><span class="tag ${tone}">${esc(word)}</span>
      <h1 class="uat-title">${esc(jobPlain(b, j))}</h1>
      <dl class="job-facts">${facts}</dl>
      <details class="technical" data-disclosure="job-${esc(j.id)}-tech"><summary>Technical details <span>${esc(j.id)}</span></summary><div class="technical-body">${note}
        <details class="technical" data-disclosure="job-${esc(j.id)}-meta"><summary>Everything recorded on the job</summary>${technicalFields(j)}</details></div></details></div>`;
  }
  // The Agents tab's list of work, in plain words: what is being done now, what is next, and what is waiting.
  const QUEUE_NEXT_ROWS = 5;
  function agentQueue(b,now) {
    const s=overviewModel(b,now), live=s.jobs.filter(LIVE), q=((b&&b.queueForecast)||{}).jobs||{};
    const start=j=>Date.parse((q[j.id]||{}).startAt||'')||Infinity;
    const working=live.filter(j=>j.status==='claimed'), next=live.filter(j=>j.status==='open').sort((a,c)=>start(a)-start(c));
    const waiting=live.filter(j=>j.status==='blocked').sort((a,c)=>(Date.parse((a.hold||{}).check_at||'')||Infinity)-(Date.parse((c.hold||{}).check_at||'')||Infinity));
    const rows=list=>list.map(j=>jobRow(b,j,now)).join('');
    const rest=next.slice(QUEUE_NEXT_ROWS);
    return `${section('Working on now',working.length,rows(working)||empty('Nothing is being worked on right now.'))}
      ${section('Up next',next.length,(rows(next.slice(0,QUEUE_NEXT_ROWS))||empty('Nothing is waiting its turn.'))+(rest.length?`<details class="technical job-more" data-disclosure="queue-next"><summary>${rest.length} more in the queue</summary>${rows(rest)}</details>`:''))}
      ${waiting.length?`<details class="technical job-more" data-disclosure="queue-waiting"><summary>Waiting for something first · ${waiting.length}</summary><p class="meta">These cannot start yet: a video has to go public, a test has to finish, or an earlier job comes first.</p>${rows(waiting)}</details>`:''}`;
  }

  function agentReason(raw, row = {}, chain = {}) {
    const text = String(raw || '');
    const stamp = row.until || chain.until || (text.match(/\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z/) || [])[0];
    const when = Date.parse(stamp || '');
    const back = Number.isFinite(when) ? new Date(when).toLocaleString('en-GB', {
      timeZone: 'Europe/London', weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit'
    }) : '';
    if (/usage|rate.limit|credit.*(?:out|limit)|out.*credit/i.test(text)) return 'Out of usage' + (back ? ', back ' + back : '');
    if (/acknowledgement|inbox delivered|not progressed/i.test(text)) return 'Not responding' + (back ? ', retry ' + back : '');
    return text.replace(/\([^)]*(?:J\d+|probe)[^)]*\)/gi, '')
      .replace(/\bJ\d+\b/g, '').replace(/\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z/g,
        value => new Date(value).toLocaleString('en-GB', {timeZone:'Europe/London', weekday:'short', day:'numeric', month:'short', hour:'2-digit', minute:'2-digit'}))
      .replace(/\s+/g, ' ').trim();
  }

  function agents(b, now) {
    const m = b.models || {}, jobs = ((b.owb || {}).jobs) || [], c = m.chief || {}, s = summary(b, now);
    const status = Object.fromEntries((m.models || []).map(x => [x.id, x]));
    // Working first, then idle, then unavailable (red). Content of each row is unchanged.
    const rank = { green: 0, amber: 1, red: 2 };
    const teamRows = Object.entries(AGENTS).map(([id, name]) => {
      const mine = jobs.filter(j => j.by === id && j.status === "claimed");
      const chain = (m.chiefChain || []).find(r => r.agent === id) || {};
      let why = mine.length ? "Working on: " + mine.map(j => lowerFirst(jobPlain(b, j))).join(" · ")
        : (status[id] || {}).why || chain.why || (id === "macbook" ? "waits for a MacBook job, plugged in and idle" : "no job right now");
      let [st, word] = agentLight(id, mine.length, (status[id] || {}).status, c.agent === id && m.fresh !== false);
      if (id === "macbook" && !mine.length) { const mbs = macbookState(macbook, now); st = mbs[0]; word = mbs[1]; why = mbs[2]; }
      why = mine.length ? why : agentReason(why, status[id] || {}, chain);
      const href = mine[0] ? jobRoute(mine[0].id) : "#agents";
      return { st, html: `<a class="row agent" href="${href}"><span class="dot ${esc(st)}"></span><div class="body"><b>${esc(name)} <span class="tag ${st}">${word}</span>${c.agent === id ? ' <span class="tag">Chief</span>' : ""}</b>
        <span class="meta">${esc(clip(why, 110))}</span></div><span class="chev">›</span></a>` };
    }).sort((a, b) => (rank[a.st] ?? 9) - (rank[b.st] ?? 9));
    const team = teamRows.map(r => r.html).join("");
    const mini = (((b.machines || {}).machines) || []).find(x => x.id === "mini") || {};
    const idleAlarm = (mini.idleAlarm || {}).message;
    const relayWarnings = (idleAlarm ? `<p class="meta" role="alert">${esc(idleAlarm)}</p>` : "") +
      (mini.hardPins || []).map(line => `<p class="meta">${esc(line)}</p>`).join("");
    const pools = (b.credits || {}).pools || {};
    // Every pool gets two left-to-right bars (Used vs Time) and a monthly plan verdict (Ben, 17 Nov 2026, J2985).
    // Grok Bot shares Cursor's weekly allowance on grok.com/dashboard/billing, so they share one Cursor & Grok card.
    const chain = Object.fromEntries((m.chiefChain || []).map(r => [r.agent, r]));
    const tile = (name, id, alias) => {
      const pm = poolMeter(id, pools[id], (b.credits || {}), now);
      if (!pm) {
        const [tone, word, note] = meterless(chain[alias], status[alias], now);
        return `<a class="credit" href="/ai"><div class="credit-top"><span>${esc(name)}</span><b class="${tone}">${esc(word)}</b></div><small>${esc(note)}</small></a>`;
      }
      const paceLine = ((((b.credits || {}).pace || {}).plans || {})[id] || {}).line || "";
      const usedW = pm.usedShare != null ? Math.max(pm.usedShare > 0 ? 2 : 0, Math.round(pm.usedShare * 100)) : 0;
      const timeW = pm.timeShare != null ? Math.max(pm.timeShare > 0 ? 2 : 0, Math.round(pm.timeShare * 100)) : 0;
      const bars = `<div class="credit-bars">` +
        (pm.usedShare != null ? `<div class="cbar"><div class="cbar-head"><strong>Used</strong><span>${esc(pm.usedDetail)}</span></div><div class="bar"><i class="${pm.tone}" style="width:${usedW}%"></i></div></div>` : "") +
        (pm.timeShare != null ? `<div class="cbar"><div class="cbar-head"><strong>Time</strong><span>${esc(pm.timeDetail)}</span></div><div class="bar"><i class="time" style="width:${timeW}%"></i></div></div>`
          : `<div class="cbar"><div class="cbar-head"><strong>Time</strong><span>${esc(pm.timeDetail || pm.windowEnd)}</span></div></div>`) +
        `</div>`;
      return `<a class="credit" href="/ai"><div class="credit-top"><span>${esc(name)}</span><b class="${pm.tone}">${esc(pm.fig)}${pm.paceWord ? `<span class="credit-pace">· ${esc(pm.paceWord)}</span>` : ""}</b></div>` +
        (pm.planLine ? `<div class="credit-plan">${esc(pm.planLine)}</div>` : "") +
        bars +
        (pm.verdict ? `<div class="credit-verdict">${esc(pm.verdict)}</div>` : "") +
        (paceLine ? `<div class="credit-verdict">${esc(paceLine)}</div>` : "") +
        (pm.extraNote ? `<small>${esc(pm.extraNote)}</small>` : "") + `</a>`;
    };
    const credit = [["Flow", "flow"], ["ElevenLabs", "elevenlabs"], ["Vertex", "vertex"],
      ["Claude", "claude", "claude"], ["Codex", "codex"], ["Cursor & Grok", "cursor", "chief"], ["Gemini", "gemini", "gemini"]]
      .filter(([, id, alias]) => pools[id] || alias).map(([name, id, alias]) => tile(name, id, alias)).join("");
    return `<header class="top"><h1>Agents</h1><a class="more" href="/ai">Details ›</a></header>
      <p class="meta">AI agents, their status, and usage credits.</p>${relayWarnings}
      ${jobTiles(s.jobs)}
      <div class="chief-card"><span class="dot ${c.agent ? "green" : "red"}"></span><div class="body"><b>Chief: ${esc(c.name || "nobody")} <span class="tag ${c.agent ? "green" : "red"}">${c.agent ? "Coordinating" : "Down"}</span></b>
        <span class="meta">${c.agent ? "Online · coordinating production" : "No Chief up: jobs wait"}</span></div></div>
      ${section("Agent team", Object.keys(AGENTS).length, team)}
      ${agentQueue(b,now)}
      ${p24Totals(b)}
      ${section("Credits", null, `<div class="credits">${credit}</div><p class="meta">Used vs time in the current window, plus plan advice from verified billing cycles or labelled rolling history. The board advises only; changing a plan is Ben's.</p>`, ' <a class="more" href="/ai">See all</a>')}`;
  }

  const CREDIT_WEEKLY = new Set(["claude", "codex", "codex-macbook", "cursor", "gemini"]);
  const CREDIT_MONS = { jan: 0, feb: 1, mar: 2, apr: 3, may: 4, jun: 5, jul: 6, aug: 7, sep: 8, oct: 9, nov: 10, dec: 11 };
  const CREDIT_DAYS = { sun: 0, mon: 1, tue: 2, wed: 3, thu: 4, fri: 5, sat: 6 };

  function londonShortDate(ms) {
    return new Date(ms).toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short", timeZone: "Europe/London" }).replace(/,/g, "");
  }
  function londonClock(ms) {
    return new Date(ms).toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit", hour12: false, timeZone: "Europe/London" });
  }
  function londonParts(ms) {
    const p = Object.fromEntries(new Intl.DateTimeFormat("en-GB", {
      timeZone: "Europe/London", year: "numeric", month: "2-digit", day: "2-digit", weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false
    }).formatToParts(new Date(ms)).map(x => [x.type, x.value]));
    return { y: Number(p.year), m0: Number(p.month) - 1, d: Number(p.day), h: Number(p.hour) % 24, min: Number(p.minute), dow: CREDIT_DAYS[String(p.weekday || "").slice(0, 3).toLowerCase()] };
  }
  function londonWallToUtc(y, m0, d, h, min) {
    const guess = Date.UTC(y, m0, d, h, min);
    const p = londonParts(guess);
    return guess - (Date.UTC(p.y, p.m0, p.d, p.h, p.min) - guess);
  }
  function parseClock24(hh, mm, ampm) {
    let h = Number(hh), m = Number(mm || 0);
    const ap = String(ampm || "").toLowerCase();
    if (ap === "am" && h === 12) h = 0;
    else if (ap === "pm" && h < 12) h += 12;
    return [h, m];
  }
  function parseWeeklyReset(noteStr, refMs) {
    const s = String(noteStr || "");
    const mClause = s.match(/weekly[^;]*?resets?\s+(?:on\s+|at\s+)?([^;()]+)/i) || s.match(/\bresets?\s+(?:on\s+|at\s+)?([^;()]+)/i);
    if (!mClause) return null;
    const raw = mClause[1].trim();
    if (/^\d+%\s*used/i.test(raw)) return null;
    const refYear = new Date(refMs).getUTCFullYear();
    const dm = raw.match(/^(?:(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*\s+)?(\d{1,2})\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*(?:\s+(\d{4}))?(?:\s+(\d{1,2}):(\d{2})\s*([ap]m)?\s*(UTC|GMT|Z)?)?/i);
    const md = !dm && raw.match(/^(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+(\d{1,2})(?:,?\s+(\d{4}))?(?:\s+(\d{1,2}):(\d{2})\s*([ap]m)?\s*(UTC|GMT|Z)?)?/i);
    if (dm || md) {
      const match = dm || md;
      const day = Number(dm ? match[1] : match[2]), mon0 = CREDIT_MONS[(dm ? match[2] : match[1]).slice(0, 3).toLowerCase()];
      const year = match[3] ? Number(match[3]) : refYear;
      const [h, m] = parseClock24(match[4] || 0, match[5], match[6]);
      const build = yr => match[7] ? Date.UTC(yr, mon0, day, h, m) : londonWallToUtc(yr, mon0, day, h, m);
      let endMs = build(year);
      if (!match[3] && endMs < refMs - 60 * 864e5) endMs = build(year + 1);
      return { endMs, hasClock: match[4] != null, label: `resets ${londonShortDate(endMs)}${match[4] != null ? ', ' + londonClock(endMs) : ''}` };
    }
    const wd = raw.match(/^(mon|tue|wed|thu|fri|sat|sun)[a-z]*\s+(\d{1,2})(?::(\d{2}))?\s*([ap]m)?\s*(UTC|GMT|Z)?/i);
    if (wd) {
      const targetDow = CREDIT_DAYS[wd[1].slice(0, 3).toLowerCase()];
      const isUtc = Boolean(wd[5]);
      const [h, m] = parseClock24(wd[2], wd[3], wd[4]);
      const rp = isUtc ? {y: new Date(refMs).getUTCFullYear(), m0: new Date(refMs).getUTCMonth(), d: new Date(refMs).getUTCDate()} : londonParts(refMs);
      for (let off = 0; off <= 7; off++) {
        const cand = isUtc ? Date.UTC(rp.y, rp.m0, rp.d + off, h, m) : londonWallToUtc(rp.y, rp.m0, rp.d + off, h, m);
        if ((isUtc ? new Date(cand).getUTCDay() : londonParts(cand).dow) === targetDow && cand >= refMs - 1800e3) {
          return { endMs: cand, hasClock: true, label: `resets ${londonShortDate(cand)}, ${londonClock(cand)}` };
        }
      }
    }
    return null;
  }

  function resolvePlanMeta(id, pool, credits) {
    const cyc = ((credits || {}).cycles || {})[id] || {};
    const plans = (credits || {}).plans || [];
    const matchRe = id === "flow" || id === "gemini" || id === "vertex" ? /google/i
      : id === "cursor" ? /cursor|grok/i : id === "codex" || id === "codex-macbook" ? /chatgpt|codex/i
      : id === "claude" ? /claude/i : id === "elevenlabs" ? /elevenlabs/i : null;
    const sub = plans.find(p => Array.isArray(p.pools) && p.pools.includes(id)) || (matchRe ? plans.find(p => matchRe.test(p.name || "")) : null) || {};
    const start = cyc.start || (pool && pool.since) || sub.cycleStart || "";
    const renews = sub.billingVerified === false ? "" : cyc.renews || (pool && pool.renews) || sub.renews || "";
    const aw = (pool && pool.allowanceWindow) || (sub.allowanceWindows || {})[id] || {};
    const allowanceStartMs = aw.verified === true ? Date.parse(aw.start || "") : NaN;
    const allowanceEndMs = aw.verified === true ? Date.parse(aw.end || "") : NaN;
    const gbp = cyc.gbp != null ? cyc.gbp : sub.gbp;
    const currentGbp = cyc.currentGbp != null ? cyc.currentGbp : sub.currentGbp;
    const planName = (cyc.planName || sub.name || "").replace(/\s*\(30 TB\)|\s*\(shared plan\)|\s*\(Codex\)|\s*\(top tier\)/gi, "").trim();
    const startMs = /^\d{4}-\d{2}-\d{2}$/.test(start) ? Date.parse(start + "T00:00:00Z") : NaN;
    const endMs = /^\d{4}-\d{2}-\d{2}$/.test(renews) ? Date.parse(renews + "T00:00:00Z") : NaN;
    const renewLabel = !isNaN(endMs) ? `renews ${londonShortDate(Date.parse(renews + "T12:00:00Z"))}` : "";
    const priceBit = currentGbp && gbp && currentGbp !== gbp ? `£${currentGbp}/mo now (£${gbp} planned)`
      : gbp != null ? `£${gbp}/mo` : "";
    const shared = id === "gemini" || id === "vertex";
    const planLine = [planName, priceBit ? (shared ? `${priceBit} shared` : priceBit) : "", renewLabel || (planName ? "billing renewal date unread · rolling history" : "")]
      .filter(Boolean).join(" · ");
    return {
      planName, gbp, currentGbp, start, renews, startMs, endMs, renewLabel, planLine, allowanceStartMs, allowanceEndMs, shared,
      usageNote: cyc.usageNote || sub.usageNote || "",
      billingNote: cyc.billingNote || sub.billingNote || "",
      next: cyc.next || sub.next || "",
    };
  }

  function buildPlanVerdict(id, pool, credits, pmMeta, used, total, usedShare, stale, isWeekly, now) {
    if (stale || usedShare == null) return "";
    if (id === "vertex") return "Included in Google AI Ultra (£75.18/mo Cloud credit; tier follows Flow)";
    const wkAll = (pool && pool.weeklyHistory) || [];
    if (id === "gemini") {
      if (!wkAll.length) return "Included in Google AI Ultra (tier follows Flow)";
      const hits = wkAll.filter(w => w.hitLimit).length;
      const avg = Math.round(wkAll.reduce((a, w) => a + Number(w.peakUsed || 0), 0) / wkAll.length);
      return `Included in Google AI Ultra · hit weekly limit ${hits} of ${wkAll.length} ${wkAll.length === 1 ? "week" : "weeks"} (avg ${avg}%/wk)`;
    }
    const tiers = ((credits || {}).tiers || {})[id] || [];
    const cur = tiers.find(t => t.current);
    const hasCycleBounds = !isNaN(pmMeta.startMs) && !isNaN(pmMeta.endMs) && pmMeta.endMs > pmMeta.startMs;
    const wkSpanDays = wkAll.length && wkAll[0].firstAt ? (now - Date.parse(wkAll[0].firstAt)) / 864e5 : 0;
    const cycleDaysElapsed = hasCycleBounds ? (now - pmMeta.startMs) / 864e5 : wkSpanDays;
    const monthPct = hasCycleBounds ? Math.round(Math.max(0, Math.min(100, ((now - pmMeta.startMs) / (pmMeta.endMs - pmMeta.startMs)) * 100))) : null;
    if (!hasCycleBounds && !wkAll.length) return "";
    if (cycleDaysElapsed < 7) {
      const dIn = Math.max(1, Math.floor(Math.max(0, cycleDaysElapsed)));
      if (id === "flow" && pmMeta.next) {
        const past = pool.pastCycleMaxUsed ? `; last cycle used ${Math.round(pool.pastCycleMaxUsed).toLocaleString("en-GB")}` : "";
        return `Verdict after 1 week of cycle (${dIn}d in) · Keeping Ultra (£189.99) this month (9 Nov decision${past}), then review £90 tier (10,000)`;
      }
      return `Verdict after 1 week (${dIn}d of ${monthPct == null ? "rolling history" : "billing cycle"})`;
    }
    if (isWeekly) {
      const wkIn = wkAll.filter(w => w.inCycle);
      const wks = wkIn.length ? wkIn : (wkAll.length ? wkAll : [{ peakUsed: Math.round(usedShare * 100), hitLimit: usedShare >= 1 }]);
      const hits = wks.filter(w => w.hitLimit).length;
      const avgWk = Math.round(wks.reduce((a, w) => a + Number(w.peakUsed || 0), 0) / wks.length);
      const basis = cur && (cur.quotaId || cur.name);
      const comparable = wkAll.filter(w => !w.quotaId || w.quotaId === basis);
      const uncertain = wkAll.some(w => !w.quotaId || w.quotaId !== basis || w.windowUnknown);
      const maxWk = Math.max(...comparable.map(w => Number(w.peakUsed || 0)), Math.round(usedShare * 100));
      const subHit = wkAll.some(w => w.sublimitHit) || /\bfable\s+100%\s+used\b/i.test((pool.latest || {}).note || "");
      if (hits > 0) return `Keep: hit its weekly limit ${hits} of ${wks.length} ${wks.length === 1 ? "week" : "weeks"} (avg ${avgWk}%/wk)${wks.some(w => w.partial) ? " · partial observed windows; full-week use unknown" : ""}${hasCycleBounds ? "" : " · rolling history"}`;
      if (!cur) return "";
      if (uncertain) return `Keep: quota history unknown or plan/allowance changed; no downgrade advice (${hasCycleBounds ? "billing cycle" : "rolling history"})`;
      if (tiers.some(t => t.verified === false)) return "Keep: tier allowances unverified; no downgrade advice";
      const cheaper = tiers.filter(t => t.gbp < cur.gbp && t.allow >= maxWk / 100 * cur.allow * 1.15 && !subHit).sort((a, b) => a.gbp - b.gbp);
      if (cheaper.length && comparable.filter(w => !w.partial).length >= 2) {
        const b = cheaper[0];
        return `Could drop to ${b.name} (£${b.gbp}): peak weekly use ${Math.round(maxWk)}% (avg ${avgWk}%/wk across ${wks.length} weeks${monthPct != null ? `, ${monthPct}% of the month gone` : ""})`;
      }
      const nextDown = tiers.filter(t => t.gbp < cur.gbp).sort((a, b) => b.gbp - a.gbp)[0];
      const why = nextDown && maxWk > nextDown.allow
        ? `used ${Math.round(maxWk)}% of weekly limit (above ${nextDown.name}'s ${nextDown.allow}%${subHit ? "; Fable hit 100%" : ""})`
        : subHit ? "Fable model hit 100% weekly limit" : `avg ${avgWk}%/wk`;
      return `Keep ${cur.name} (£${cur.gbp}): ${why}`;
    }
    if (tiers.some(t => t.verified === false)) return "Keep: tier allowances unverified; no downgrade advice";
    if (!cur || used == null || !total || !monthPct) return "";
    const projectedSafe = (monthPct > 0 ? used / (monthPct / 100) : used) * 1.15;
    const histFloor = Math.max(used, Number(pool.pastCycleMaxUsed || 0), projectedSafe);
    const cheaper = tiers.filter(t => t.gbp < cur.gbp && t.allow >= histFloor).sort((a, b) => a.gbp - b.gbp);
    const uFmt = Math.round(used).toLocaleString("en-GB"), tFmt = Math.round(total).toLocaleString("en-GB");
    if (cheaper.length) {
      const b = cheaper[0];
      return `Could drop to ${b.name} (£${b.gbp}): used ${uFmt} of its ${tFmt} allowance with ${monthPct}% of the month gone`;
    }
    const nextDown = tiers.filter(t => t.gbp < cur.gbp).sort((a, b) => b.gbp - a.gbp)[0];
    const reason = nextDown && used > nextDown.allow
      ? ` (${nextDown.name}'s ${Number(nextDown.allow).toLocaleString("en-GB")} would have run out)`
      : nextDown && Number(pool.pastCycleMaxUsed || 0) > nextDown.allow
      ? ` (last cycle used ${Math.round(pool.pastCycleMaxUsed).toLocaleString("en-GB")}, above ${nextDown.name}'s ${Number(nextDown.allow).toLocaleString("en-GB")})`
      : "";
    return `Keep ${cur.name} (£${cur.gbp}): used ${uFmt} of its ${tFmt} allowance with ${monthPct}% of the month gone${reason}`;
  }

  // Two bars per pool (Used vs Time, both filling left to right), London reset/renewal times, pace colour, and monthly verdict (J2985).
  function poolMeter(id, pool, credits, now) {
    if (!pool || !pool.latest) return null;
    const lt = pool.latest, unit = pool.unit, isWeekly = CREDIT_WEEKLY.has(id) || unit === "%";
    const pmMeta = resolvePlanMeta(id, pool, credits || {});
    const curTier = (((credits || {}).tiers || {})[id] || []).find(t => t.current);
    let total = lt.total || (unit === "%" ? 100 : null), used = null, usedDetail = "";
    if (unit === "%") {
      used = lt.left != null ? Math.max(0, total - Number(lt.left)) : null;
      usedDetail = used != null ? `${Math.round(used)}% of weekly limit` : "";
    } else if (unit === "GBP") {
      const month = new Date(now).toISOString().slice(0, 7);
      const vals = (pool.series || []).filter(p => p[1] != null && (pmMeta.start ? String(p[0]) >= pmMeta.start : String(p[0]).slice(0, 7) === month)).map(p => Number(p[1]));
      const startBal = pool.first && pool.first.left != null ? Number(pool.first.left) : (vals.length ? Math.max(...vals, Number(lt.left || 0)) : null);
      total = lt.total || (curTier ? Number(curTier.allow) : null) || startBal;
      if (startBal != null && lt.left != null) used = Math.max(0, startBal - Number(lt.left));
      else if (total != null && lt.left != null) used = Math.max(0, total - Number(lt.left));
      usedDetail = used != null && total
        ? (curTier ? `£${used.toFixed(2)} of £${Number(total).toFixed(2)}/mo (£${Number(lt.left).toFixed(2)} avail)` : `£${used.toFixed(2)} of £${Number(total).toFixed(0)} this month`)
        : `£${Number(lt.left || 0).toFixed(2)} avail`;
    } else {
      if (!total && curTier) total = Number(curTier.allow);
      if (!total && pool.first && pool.first.total) total = Number(pool.first.total);
      used = total != null && lt.left != null ? Math.max(0, total - Number(lt.left)) : null;
      usedDetail = used != null && total ? `${Math.round(used).toLocaleString("en-GB")} of ${Math.round(total).toLocaleString("en-GB")}` : `${Number(lt.left || 0).toLocaleString("en-GB")} left`;
    }
    const usedShare = total && used != null ? Math.max(0, Math.min(1, used / total)) : null;
    const atMs = Date.parse(lt.at || ""), ageH = isNaN(atMs) ? Infinity : (now - atMs) / 36e5;
    let stale = ageH > 30;
    let expiredWindow = false;
    const lastDate = !isNaN(atMs) ? new Date(atMs).toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "Europe/London" }) : "";

    let timeShare = null, windowEnd = "", timeDetail = "Time unavailable · allowance reset/window unread";
    if (isWeekly) {
      const wr = parseWeeklyReset(lt.note, !isNaN(atMs) ? atMs : now);
      if (wr) {
        windowEnd = wr.label;
        expiredWindow = now >= wr.endMs;
        stale = stale || expiredWindow;
        const startMs = wr.endMs - 7 * 864e5;
        timeShare = Math.max(0, Math.min(1, (now - startMs) / (7 * 864e5)));
        timeDetail = `${Math.round(timeShare * 100)}% of week · ${wr.label}`;
      }
    } else if (!isNaN(pmMeta.allowanceStartMs) && !isNaN(pmMeta.allowanceEndMs) && pmMeta.allowanceEndMs > pmMeta.allowanceStartMs) {
      windowEnd = `allowance resets ${londonShortDate(pmMeta.allowanceEndMs)}, ${londonClock(pmMeta.allowanceEndMs)}`;
      expiredWindow = now >= pmMeta.allowanceEndMs;
      stale = stale || expiredWindow;
      timeShare = Math.max(0, Math.min(1, (now - pmMeta.allowanceStartMs) / (pmMeta.allowanceEndMs - pmMeta.allowanceStartMs)));
      timeDetail = `${Math.round(timeShare * 100)}% of allowance window · ${windowEnd}`;
    } else if (!isNaN(pmMeta.startMs) && !isNaN(pmMeta.endMs) && pmMeta.endMs > pmMeta.startMs) {
      windowEnd = pmMeta.renewLabel;
      timeShare = Math.max(0, Math.min(1, (now - pmMeta.startMs) / (pmMeta.endMs - pmMeta.startMs)));
      timeDetail = `${Math.round(timeShare * 100)}% of month · ${windowEnd}`;
    }

    if (!isWeekly && timeShare == null && !isNaN(pmMeta.allowanceEndMs)) {
      windowEnd = `allowance resets ${londonShortDate(pmMeta.allowanceEndMs)}, ${londonClock(pmMeta.allowanceEndMs)} · start unread; Time unavailable`;
      expiredWindow = now >= pmMeta.allowanceEndMs;
      stale = stale || expiredWindow;
      timeDetail = windowEnd;
    }
    if (expiredWindow) { timeShare = null; timeDetail = "Previous window ended · awaiting refreshed reading"; }
    let tone = "green", paceWord = "";
    if (stale) {
      tone = "amber";
      paceWord = expiredWindow ? "historical · awaiting refreshed reading" : lastDate ? `read ${lastDate}` : "reading stale";
    } else if (usedShare != null) {
      const diff = timeShare != null ? usedShare - timeShare : 0;
      if (usedShare >= 1) { tone = "red"; paceWord = "at limit"; }
      else if (timeShare != null && diff > 0.20) { tone = "red"; paceWord = "ahead of time"; }
      else if (timeShare != null && diff > 0.08) { tone = "amber"; paceWord = "ahead of time"; }
      else if (timeShare != null && diff < -0.12) { tone = "blue"; paceWord = "using little"; }
      else { tone = "green"; paceWord = timeShare != null ? "on pace" : ""; }
    }

    const baseFig = usedShare != null ? `${Math.round(usedShare * 100)}% used`
      : unit === "GBP" ? `£${Number(lt.left).toFixed(0)} avail` : `${Number(lt.left || 0).toLocaleString("en-GB")} left`;
    // A reading older than 30 hours always carries its date, never a bare percentage (J2985).
    const fig = stale && lastDate ? `${baseFig} · ${lastDate}` : baseFig;

    const noteStr = String(lt.note || "");
    const splitMatch = noteStr.match(/Weekly included usage\s+\d{1,3}%\s+used\s*\(([^)]+)\)/i);
    const fableHit = /\bfable\s+100%\s+used\b/i.test(noteStr);
    const extras = [];
    if (stale) extras.push(lastDate ? `last read ${lastDate}` : "reading stale");
    if (id === "cursor") {
      extras.push(splitMatch ? `${splitMatch[1]} (Grok Bot runs on Cursor's weekly allowance)` : "Grok Bot runs on Cursor's weekly allowance");
      if (pmMeta.billingNote) extras.push(pmMeta.billingNote);
    }
    if (fableHit) extras.push("Fable model weekly limit 100% used");
    if (id === "flow" && pmMeta.usageNote) extras.push(pmMeta.usageNote);
    if (pmMeta.next) extras.push(pmMeta.next);
    const extraNote = extras.join(" · ");
    const verdict = buildPlanVerdict(id, pool, credits, pmMeta, used, total, usedShare, stale, isWeekly, now);
    const note = [usedDetail, windowEnd, verdict, extraNote].filter(Boolean).join(" · ");
    return { share: usedShare, usedShare, timeShare, fig, tone, paceWord, usedDetail, timeDetail, windowEnd, planLine: pmMeta.planLine, verdict, extraNote, note };
  }
  function meterless(row, st, now) {
    row = row || {}; st = st || {};
    const until = Date.parse(row.until || st.until || "");
    const back = until > now ? "back " + new Date(until).toLocaleString("en-GB", {weekday: "short", hour: "2-digit", minute: "2-digit", timeZone: "Europe/London"}) : "";
    const up = row.agent ? row.up : st.status === "green";
    if (!row.agent && !st.id) return ["amber", "—", "no reading"];
    return up ? ["green", "Up", "no meter published"] : ["red", "Out", back || "out of usage"];
  }

  // A scheduled video we can't vouch for gets one small warning; everything verified stays quiet.
  function readiness(v, at, now) {
    const flag = benFlags(v)[0];
    if (flag) return flag.text;
    if (v.approved && v.approved.warn) return v.approved.warn;
    const yt = v.youtube || {};
    if (!yt.videoId && yt.state !== "scheduled" && at - now < 7 * 864e5) return "Not uploaded to YouTube yet";
    if (yt.videoId && yt.state !== "scheduled" && yt.state !== "live") return "YouTube shows it unscheduled";
    return "";
  }

  // The plan, per channel, from each channel's own publishing slots (Ben, 24 Nov 2026: "I'd just like to know an
  // overview of if this plan is correct").
  const SLOT_DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
  function slotsText(slots) {
    const byTime = new Map();
    for (const s of slots || []) { const [d, t] = s.split(" "); byTime.set(t, (byTime.get(t) || []).concat([d])); }
    return [...byTime].map(([t, ds]) => `${ds.sort((a, c) => SLOT_DAYS.indexOf(a) - SLOT_DAYS.indexOf(c)).join(", ")} ${t}`).join("; ");
  }
  function planOverview(b) {
    const chans = (b.channels || []).filter(c => c && c.cadence && ((c.cadence.long || []).length || (c.cadence.short || []).length));
    if (!chans.length) return "";
    const line = c => {
      const L = c.cadence.long || [], S = c.cadence.short || [];
      const longs = L.length ? `<b>${L.length} long film${L.length === 1 ? "" : "s"}</b> a week (${esc(slotsText(L))})` : "No long films";
      const shorts = S.length ? `<b>${S.length} Short${S.length === 1 ? "" : "s"}</b> (${esc(slotsText(S))})` : "no Shorts";
      return `<div class="plan-line"><b>${esc(c.name || c.label)}</b><span class="meta">${longs} · ${shorts}</span></div>`;
    };
    const total = chans.reduce((n, c) => n + (c.cadence.long || []).length, 0), shorts = chans.reduce((n, c) => n + (c.cadence.short || []).length, 0);
    return `<details class="sched-plan"><summary>The plan: ${total} long films and ${shorts} Shorts a week</summary>${chans.map(line).join("")}<p class="meta">London time · each channel's own publishing days.</p></details>`;
  }
  function scheduleTab(b, now) {
    const vs=uniqueVideos(((b.tracker||{}).videos)||[]);
    const rows = schedule(vs, now, b.channels), actualWeek=scheduledThisWeek(vs,now), bounds=weekDates(now);
    const day = at => new Date(at).toLocaleDateString("en-GB", { timeZone: "Europe/London", weekday: "long", day: "numeric", month: "short" });
    const time = at => new Date(at).toLocaleTimeString("en-GB", { timeZone: "Europe/London", hour: "2-digit", minute: "2-digit" });
    const item = r => { const warn = readiness(r.v, r.at, now);
      // The day heading and this line say when, so the row drops "Scheduled for Wed 11 Nov 2026 11:30 London".
      return row(r.v, `<span class="meta when">${esc(time(r.at))}${r.scheduled ? "" : " · planned date"}</span>${warn ? `<span class="tag amber">⚠ ${esc(clip(warn, 80))}</span>` : ""}`, undefined, {brief: true}); };
    const byDay = list => { let out = "", last = "";
      for (const r of list) { const d = day(r.at); if (d !== last) { out += `<h3 class="day">${esc(d)}</h3>`; last = d; } out += item(r); }
      return out; };
    const planned=rows.filter(r=>!r.scheduled && londonDay(r.at)>=bounds.start && londonDay(r.at)<bounds.end);
    const next=rows.filter(r=>londonDay(r.at)>=bounds.end && londonDay(r.at)<bounds.nextEnd);
    const later=rows.filter(r=>londonDay(r.at)>=bounds.nextEnd);
    // Three matching summary chips (Videos/Review/Agents language). Not filters — week lists stay stacked below.
    // "Scheduled" = confirmed YouTube publishAt only; planned dates stay labelled in the list.
    const confirmed = rows.filter(r => r.scheduled).length;
    const chips = `<div class="seg" aria-label="Schedule counts"><div><b>${actualWeek.length}</b><span>This week</span></div><div><b>${next.length}</b><span>Next week</span></div><div><b>${confirmed}</b><span>Scheduled</span></div></div>`;
    // Always show This week then Next week (and Later). view=week is a deep-link only — never hides a week list.
    return `<header class="top"><h1>Schedule</h1></header><p class="meta">Calendar weeks · Monday–Sunday · London time</p>
      ${chips}
      ${planOverview(b)}
      ${section("This week · scheduled",actualWeek.length,byDay(actualWeek)||empty("Nothing scheduled this week."))}
      ${planned.length?section("This week · planned",planned.length,byDay(planned)):''}
      ${section("Next week",next.length,byDay(next)||empty("Nothing yet."))}
      ${later.length ? `<details class="home-fold" data-disclosure="schedule-later"><summary><b>Later</b><span>${later.length} more dated</span></summary>${byDay(later)}</details>` : ""}`;
  }

  // Urgent alerts red banner at the top of every page (Ben, 21 Nov 2026, J3292).
  function urgentBannerHtml(b) {
    const items = (((b || {}).alerts || {}).active) || [];
    if (!items.length) return "";
    const rows = items.map(a => {
      const href = a && a.href && /^#[A-Za-z0-9_=%:&./-]+$/.test(a.href) ? a.href : "#review";
      const label = a && a.kind === "approval" ? "Upload job needed" : a && a.kind === "pulled" ? "Urgent · Video pulled" : "Urgent · Watch needed";
      const cta = a && a.kind === "approval" ? "Open video ›" : href.startsWith("#uat=") || href === "#review" ? "Open watch card ›" : "Open schedule ›";
      const msg = (a && (a.message || a.text)) || "";
      return `<div class="urgent-banner-item"><div class="urgent-banner-head"><i class="urgent-banner-dot" aria-hidden="true"></i><span>${esc(label)}</span></div>`
        + `<p class="urgent-banner-text">${esc(msg)}</p>`
        + `<a class="urgent-banner-link" href="${esc(href)}">${esc(cta)}</a></div>`;
    }).join("");
    return `<div class="urgent-banner" role="alert" aria-live="assertive">${rows}</div>`;
  }

  const MARKET_NICHES = [
    ["ww2", "WW2", "Field Order History"],
    ["owb", "Space", "Orbit With Ben"],
    ["hos", "History of Science", "History of Science"],
  ];

  function fmtCompact(n) {
    const v = Number(n || 0);
    if (!Number.isFinite(v)) return "0";
    if (v >= 1e6) return (v / 1e6).toFixed(v >= 1e7 ? 0 : 1).replace(/\.0$/, "") + "M";
    if (v >= 1e3) return (v / 1e3).toFixed(v >= 1e5 ? 0 : 1).replace(/\.0$/, "") + "k";
    return String(Math.round(v));
  }

  function fmtAgeHours(h) {
    const v = Number(h || 0);
    if (!Number.isFinite(v) || v <= 0) return "new";
    if (v < 48) return `${Math.round(v)}h ago`;
    return `${Math.round(v / 24)}d ago`;
  }

  function marketPatternsCard(patterns) {
    const p = patterns || {};
    if (!p.count) return "";
    const openers = (p.title_openers || []).slice(0, 3)
      .map(o => `<span class="tag">${esc(o.label)} · ${esc(o.pct)}%</span>`).join("");
    const traits = (p.thumbnail_traits || []).slice(0, 3)
      .map(t => `<span class="tag">${esc(t.label)}${t.pct != null ? ` · ${esc(t.pct)}%` : ""}</span>`).join("");
    return `<section class="mkt-patterns" aria-label="Patterns this week">
      <h2>Patterns this week <span class="n">${esc(p.count)}</span></h2>
      <div class="mkt-panel">
        <p class="meta">Avg title length: <b>${esc(p.avg_word_count || 0)} words</b> · Searched subject first: <b>${esc(p.pct_searched_name || 0)}%</b> · How/Why: <b>${esc(p.pct_how_why || 0)}%</b> · Number: <b>${esc(p.pct_has_number || 0)}%</b></p>
        ${openers ? `<div class="flags">${openers}</div>` : ""}
        ${traits ? `<div class="flags">${traits}</div>` : ""}
      </div>
    </section>`;
  }

  function marketBreakoutCard(item) {
    const nicheMeta = MARKET_NICHES.find(([slug]) => slug === item.niche) || [item.niche || "", item.niche || "", ""];
    const fmt = item.format === "short" ? "Short" : "Long";
    const mult = item.multiple != null ? `${Number(item.multiple).toFixed(1)}× median` : "new baseline";
    const vph = `${fmtCompact(item.viewsPerHour)}/hr`;
    const thumbSrc = /^https:\/\//.test(String(item.thumbnail || "")) ? item.thumbnail : "";
    const tierBadge = item.tier === "rising" ? '<span class="tag green">Rising</span>' : "";
    const thumbInfo = item.thumbTags && item.thumbTags.grade && item.thumbTags.grade !== "unknown"
      ? ` · Thumb: ${esc(item.thumbTags.grade)}${item.thumbTags.fillPct != null ? ` (${esc(item.thumbTags.fillPct)}% fill)` : ""}`
      : "";
    return `<article class="mkt-card">
      <div class="mkt-top">
        ${thumbSrc ? `<div class="mkt-thumb"><img loading="lazy" alt="" src="${esc(thumbSrc)}"></div>` : ""}
        <div class="mkt-head">
          <div class="flags">
            <span class="tag">${esc(nicheMeta[1])}</span>
            <span class="tag ${fmt === "Long" ? "amber" : ""}">${fmt}</span>
            ${tierBadge}
          </div>
          <h3 class="mkt-title">${esc(item.title)}</h3>
          <p class="meta">${esc(item.channel)} · ${esc(fmtCompact(item.subscribers))} subs · ${esc(fmtAgeHours(item.ageHours))}</p>
        </div>
      </div>
      <div class="mkt-stats">
        <span><b>${esc(fmtCompact(item.views))}</b> views</span>
        <span><b>${esc(vph)}</b></span>
        <span><b class="green">${esc(mult)}</b>${thumbInfo}</span>
      </div>
      ${item.angle ? `<p class="mkt-angle"><b>Angle we could take:</b> ${esc(item.angle)}</p>` : ""}
    </article>`;
  }

  function market(b) {
    const m = (b && b.market) || {};
    const all = Array.isArray(m.breakouts) ? m.breakouts : [];
    const filtered = all.filter(it =>
      (marketNiche === "all" || it.niche === marketNiche) &&
      (marketFormat === "all" || (it.format || "long") === marketFormat)
    );
    const longsCount = all.filter(it => (it.format || "long") === "long").length;
    const shortsCount = all.filter(it => it.format === "short").length;
    const subParts = [];
    if (m.watchlistTotal) subParts.push(`${m.watchlistTotal} channels tracked`);
    if (m.farmFilteredCount) subParts.push(`${m.farmFilteredCount} farm${m.farmFilteredCount === 1 ? "" : "s"} filtered`);
    if (m.updatedAt) subParts.push(`updated ${String(m.updatedAt).slice(0, 16).replace("T", " ")} UTC`);
    const nicheChips = [["all", "All niches"], ...MARKET_NICHES.map(([slug, label]) => [slug, label])]
      .map(([v, label]) => `<button type="button" data-mf="niche" data-v="${esc(v)}" class="${marketNiche === v ? "on" : ""}">${esc(label)}</button>`).join("");
    const fmtChips = [["all", "All formats"], ["long", "Long"], ["short", "Shorts"]]
      .map(([v, label]) => `<button type="button" data-mf="fmt" data-v="${esc(v)}" class="${marketFormat === v ? "on" : ""}">${esc(label)}</button>`).join("");

    let body = "";
    if (!all.length) {
      body = `<p class="empty">${esc(m.note || "No breakouts recorded in the last 7 days yet. Daily sweep runs at 06:40 London.")}</p>`;
    } else if (!filtered.length) {
      body = '<p class="empty">No breakouts match the current filter.</p>';
    } else {
      const groups = marketNiche === "all"
        ? MARKET_NICHES
        : MARKET_NICHES.filter(([slug]) => slug === marketNiche);
      body = groups.map(([slug, label, chLabel]) => {
        const items = filtered.filter(it => it.niche === slug);
        if (!items.length) return "";
        return `<section aria-label="${esc(label)} breakouts">
          <h2>${esc(label)} <span class="n">${items.length}</span><span class="meta mkt-ch">${esc(chLabel)}</span></h2>
          ${items.map(marketBreakoutCard).join("")}
        </section>`;
      }).join("");
    }
    return `<div class="top"><h1>Market</h1></div>
      ${subParts.length ? `<p class="meta">${esc(subParts.join(" · "))}</p>` : ""}
      <div class="seg">
        <div><b>${all.length}</b><span>Breakouts (7d)</span></div>
        <div><b>${longsCount}</b><span>Long-form</span></div>
        <div><b>${shortsCount}</b><span>Shorts</span></div>
      </div>
      ${marketPatternsCard(m.patterns)}
      <div class="chips mkt-chips" role="group" aria-label="Filter by niche">${nicheChips}</div>
      <div class="chips mkt-chips" role="group" aria-label="Filter by format">${fmtChips}</div>
      ${body}`;
  }

  // Score tab (Ben, 30 Nov 2026): every video and idea scored on search, competition and busy (2 points each, out
  // of 6; needs 6), with each launch's 48-hour result beside its score so we can see whether the score predicts.
  const SCORE_CH = [["all", "All channels"], ["ww2", "Field Order History"], ["hos", "History of Science"], ["owb", "Orbit"]];
  const SCORE_VERDICT = { pass: ["green", "Pass"], amber: ["amber", "Amber"], fail: ["red", "Fail"], unscored: ["", "Not scored"] };

  function scoreGate(label, value, pts) {
    const cls = pts === 2 ? "green" : pts === 1 ? "amber" : pts === 0 ? "red" : "";
    return `<span class="tag ${cls}">${esc(label)} ${esc(value)}</span>`;
  }

  function scoreDate(iso) {
    const d = new Date(String(iso || "").slice(0, 10) + "T12:00:00Z");
    if (!iso || isNaN(d)) return "";
    return d.toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" });
  }

  // Ben, 3 Dec: "can we have a timestamp to see when this was last checked ... Is it still valid today?"
  function scoreFresh(it, now) {
    if (it.aired || ["out", "history"].includes(it.stage)) return "";
    const at = it.checkedAt ? new Date(String(it.checkedAt).slice(0, 10) + "T12:00:00Z") : null;
    if (!at || isNaN(at)) return '<p class="meta score-checked"><span class="tag amber">Never checked: re-check due</span></p>';
    const days = Math.max(0, Math.floor(((now ? +new Date(now) : Date.now()) - at.getTime()) / 86400000));
    const ago = days === 0 ? "today" : days === 1 ? "yesterday" : `${days} days ago`;
    if (it.verdict === "unscored") return `<p class="meta score-checked">Rivals checked ${esc(scoreDate(it.checkedAt))} (${esc(ago)}) <span class="tag">Searches not read yet</span></p>`;
    const state = it.checkDue ? `<span class="tag amber">${esc(it.checkDue)}</span>` : '<span class="tag green">Still valid</span>';
    return `<p class="meta score-checked">Score checked ${esc(scoreDate(it.checkedAt))} (${esc(ago)}) ${state}</p>`;
  }

  // Amber is one point short and often fixable; fail says why (Ben, 3 Dec: "what's the difference between amber and failed?").
  function scoreFix(it) {
    if (it.aired || ["out", "history"].includes(it.stage) || it.verdict === "pass") return "";
    const p = it.points || {};
    const why = [];
    if (it.audience === "other") why.push("searched mostly outside English-speaking countries");
    if (it.gap && !it.gap.ok) why.push(`page one for '${it.gap.phrase}' has only ${it.gap.weak} results a new channel can beat (needs ${it.gap.need}): pick a question with a weaker page one`);
    if (it.promise && it.promise.ok === false) why.push(`breaks the channel's one promise${it.promise.why ? ` (${it.promise.why})` : ""}`);
    if (it.promise && it.promise.ok == null) why.push("not checked yet against the channel's one promise");
    if (p.search === 1) why.push("search a little low: try a better-searched name");
    if (p.search === 0) why.push("too few searches: needs a better-searched name or another topic");
    if (p.competition === 1) why.push("competition a little high: a narrower angle");
    if (p.competition === 0) why.push("too many rival videos: a narrower angle or another topic");
    if (p.busy === 1) why.push("a busy week: move it to a quieter one");
    if (p.busy === 0) why.push(it.bigChannel ? "a 100k+ channel just covered it: move it to a quieter week" : "a very busy week: move it to a quieter one");
    if (it.verdict === "unscored") why.push("not scored yet");
    if (!why.length) return "";
    return `<p class="meta score-fix"><b>${it.verdict === "amber" ? "To fix" : "Why"}:</b> ${esc(why.join("; "))}.</p>`;
  }

  // Two scores out of 10 on every channel (Ben, 22 Dec 2026: "scoring the packaging, the title and research, and scoring
  // the video itself"): the topic with its title and thumbnail, then the finished cut, with what to fix while it still can be.
  // Both scores need 8 of 10, the first with 5 of its 6 topic points (Ben, 23 Dec 2026). scripts/film_score.py decides.
  const firstScoreOk = it => (it.firstScore || {}).ready ?? null;
  // How a live film holds people, read each morning (scorecard.watching). Ben, 28 Dec 2026.
  function watchLine(w) {
    if (!w || (w.m1 == null && w.m10 == null)) return "";
    const clock = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
    const bits = [w.m1 != null ? `${esc(w.m1)}% still there at 1 minute` : "", w.m10 != null ? `${esc(w.m10)}% at 10 minutes` : "",
      w.low ? `weakest around ${clock(w.low.at)}, where ${esc(w.low.behind)} of 100 videos this long do better` : ""].filter(Boolean);
    return `<p class="meta"><b>Watching:</b> ${bits.join(" · ")}${w.small ? " (small sample)" : ""}</p>`;
  }

  function filmScoreBlock(it, meta) {
    const f = it.filmScore;
    const covered = ((meta || {}).channels || []).includes(it.channel);
    if (!f) return covered && it.stage === "upcoming" ? '<p class="meta film-score"><b>The film:</b> not marked yet. It gets its scores once the cut is built.</p>' : "";
    if (f.calm) return '<p class="meta film-score"><b>The film:</b> a sleep film, so it is not marked. It is meant to be slow.</p>';
    const live = it.aired || ["out", "history"].includes(it.stage);
    const pack = f.packaging;
    const chip = c => `<span class="tag ${c.points === 2 ? "green" : c.points === 1 ? "amber" : c.points === 0 ? "red" : ""}">${esc(c.label)} ${c.points != null ? esc(c.points) : "?"}/2</span>`;
    const line = (n, label, total, outOf, ok, state) => {
      const cls = ok == null ? "" : ok ? "green" : "amber";
      return `<p class="meta"><b>${n}. ${label}: <span class="${cls}">${total != null ? esc(total) : "?"}/${esc(outOf)}</span></b> <span class="tag ${cls}">${esc(state)}</span></p>`;
    };
    const first = it.firstScore;
    const topicOk = it.total != null && it.total >= ((first || {}).topicMark || 5), firstOk = firstScoreOk(it);
    const firstState = firstOk == null ? "Not fully marked" : firstOk ? "Strong" : topicOk ? "Title or thumbnail to fix" : "Topic below its mark";
    const filmState = f.ready == null ? "Not fully marked" : f.ready ? (live ? "Well made" : "Ready to go live") : live ? "Below the mark" : "Fix before it goes live";
    // A must-pass with no points (Ben, 27 Dec 2026): the title's subject is seen by 0:03 and named by 0:10.
    const look = f.firstLook;
    const lookLine = !look ? "" : `<p class="meta"><b>First seconds:</b> <span class="tag ${look.ok ? "green" : look.ok === false ? "red" : ""}">${look.ok ? "Shows its subject at once" : look.ok === false ? "Subject comes too late" : "Not checked yet"}</span></p>`;
    const fixes = live ? [] : [...((pack || {}).fixes || []), ...(f.fixes || [])];
    const all = [...((pack || {}).checks || []), ...(f.checks || [])];
    const watch = watchLine((it.numbers || {}).watching);   // the morning reading replaces the hand-read 1 and 10 minute shares
    const v = f.viewers, thin = k => (((v || {}).small) || []).includes(k) ? " (small sample)" : "";
    const did = !v ? [] : [["clicked", n => `${n}% clicked when shown it`], ["homeStayed", n => `${n}% of home-page views stayed`],
      ["at1", n => `${n}% still watching at 1 minute`], ["at10", n => `${n}% at 10 minutes`]].filter(([k]) => v[k] != null && !(watch && k.startsWith("at"))).map(([k, say]) => esc(say(v[k])) + thin(k));
    const didLine = did.length ? `<p class="meta"><b>What viewers did:</b> ${did.join(" · ")}</p>` : "";
    return `<div class="film-score">
      ${first ? line(1, "Topic, title and thumbnail", first.total, first.outOf, firstOk, firstState) : ""}
      ${line(first ? 2 : 1, "The film", f.total, f.outOf, f.ready, filmState)}
      ${look && (!live || look.ok != null) ? lookLine : ""}
      ${didLine}
      ${watch}
      ${f.second ? `<p class="meta"><b>Second opinion: ${esc(f.second.mark)}/${esc(f.second.outOf)}</b>${f.total != null && f.total - f.second.mark >= 2 ? " Lower than ours. Trust the lower one." : ""}</p>` : ""}
      ${fixes.length ? `<p class="meta score-fix"><b>To fix:</b> ${fixes.map(esc).join(" ")}</p>` : ""}
      <details data-disclosure="marked-${esc(it.id)}"><summary>How it was marked</summary><div class="flags score-gates">${all.map(chip).join("")}</div>
      <ul class="meta">${all.filter(c => c.why).map(c => `<li><b>${esc(c.label)}:</b> ${esc(c.why)}.</li>`).join("")}</ul>
      <p class="meta">Marked ${esc(scoreDate(f.markedAt))}${f.blind ? ", marked without knowing the views" : f.knewResult ? ", after its results were known" : ", before its results were known"}. Each score needs ${esc(f.passMark)} out of ${esc(f.outOf)}; the film also needs no 0.</p></details>
    </div>`;
  }

  function filmRecords(meta) {
    const r = (meta || {}).records || [];
    if (!r.length) return "";
    return `<section aria-label="Records to beat"><h2>Records to beat</h2><div class="mkt-panel">
      <div class="mkt-stats">${r.map(x => `<span>${esc(x.name)}: <b>${esc(x.mark)}</b> (${esc(x.film)})</span>`).join("")}</div>
      <p class="meta">Field Order History. A film that beats one sets the new mark.</p></div></section>`;
  }

  // The bar a dated film must clear to keep its date (Ben, 2 Dec): Orbit and HOS keep a finished
  // film at 4/6 or better. Field Order History needs 5/6 (Ben, 21 Dec: "Ok to 5/6"), and so does every new topic.
  const scoreBar = it => it.channel === "ww2" ? 5 : 4;

  // Recent popular videos on the same subject. Shown, never scored, until films we have not tested yet agree (22 Dec).
  function waveLine(it) {
    const w = it.wave;
    if (!w || it.aired) return "";
    const tag = { strong: ["green", "Strong"], some: ["amber", "Some"], none: ["", "None"] }[w.level] || ["", ""];
    const what = w.hits ? `${w.hits} popular video${w.hits === 1 ? "" : "s"} on this subject in ${w.days || 90} days${w.views != null ? `, ${fmtCompact(w.views)} views` : ""}, ${w.small} from small channels` : `no popular video on this subject in ${w.days || 90} days`;
    return `<p class="meta score-wave"><b>Recent hits:</b> ${esc(what)} <span class="tag ${tag[0]}">${esc(tag[1])}</span></p>`;
  }

  function scoreCard(it, next, now, meta) {
    const p = it.points || {};
    const [vcls, vlabel] = SCORE_VERDICT[it.verdict] || SCORE_VERDICT.unscored;
    const search = it.searchMonthly != null ? `${fmtCompact(it.searchMonthly)}/mo` : (it.belowFloor ? "under 750" : "?");
    const rivals = it.busyRealPerDay != null ? it.busyRealPerDay : it.busyPerDay;   // the number the score uses
    const busy = `${rivals != null ? rivals : "?"}/day${it.bigChannel ? " + big channel" : ""}`;
    const when = (next ? "Next · " : "") + (it.stage === "idea" ? "Idea" : it.stage === "making" ? "Being made, no date yet" : it.stage === "held" ? "No date: on hold" : it.aired ? `Aired ${scoreDate(it.air)}` : `Airs ${scoreDate(it.air)}`);
    const o = it.outcome || {};
    // 14 days beside 28, 200 public views the hit line, and never "flat" before day 28 (Chief, 23 Dec; J6715).
    const early = o.views14d != null ? `<span><b>${esc(fmtCompact(o.views14d))}</b> views in 14 days <span class="tag ${o.views14d >= 200 ? "green" : ""}">${o.views14d >= 200 ? "Hit" : "Under 200"}</span></span>` : "";
    const rise = it.rising ? '<span class="tag green">Rising now</span>' : "";
    const views28 = early + (o.views28d != null ? `<span><b>${esc(fmtCompact(o.views28d))}</b> views in 28 days</span>` : "") + rise;
    let result = "";
    if (it.aired) {
      if (o.impressions48h != null) {
        const pcls = it.prediction === "as predicted" ? "green" : it.prediction === "better than predicted" ? "amber" : "red";
        result = `<div class="mkt-stats">
          <span><b>${esc(fmtCompact(o.impressions48h))}</b> impressions in 48 h</span>
          ${o.ctr48h != null ? `<span><b>${esc(o.ctr48h)}%</b> click rate</span>` : ""}
          ${it.prediction ? `<span class="tag ${pcls}">${esc(it.prediction[0].toUpperCase() + it.prediction.slice(1))}</span>` : ""}
          ${views28}
        </div>`;
      } else {
        result = `<div class="mkt-stats"><span>48-hour result pending${o.note ? `: ${esc(o.note)}` : ""}</span>${views28}</div>`;
      }
    } else if (it.expect) {
      result = `<div class="mkt-stats"><span>Expect: <b>${esc(it.expect)}</b></span></div>`;
    }
    // Each fact once (Ben, 8 Dec: "Seems to repeated text"): the gates above already show search, competition and
    // audience, so top markets are added only when the basis does not already name them, and never as "none".
    const markets = it.topMarkets && !/^none$/i.test(it.topMarkets) && !/top markets/i.test(it.basis || "") ? `Top markets: ${it.topMarkets}` : "";
    const extra = [markets, it.basis || "", it.note || ""].filter(Boolean).join(" · ");
    // Ben, 9 Dec: "search first, then the view quality we get from search determines if it'll be suggested". Two
    // checks per launched film: did searchers click, and did YouTube start showing it by itself within a week?
    const rc = it.reach || {};
    const reachBits = [];
    if (it.aired && rc.search) {
      const ctr = rc.search.ctr != null ? `${rc.search.ctr}% clicked` : "click rate not read";
      reachBits.push(`<span>Search impressions Studio counted, first ${rc.search.window === "7d" ? "7 days" : "48 h"}: <b>${esc(fmtCompact(rc.search.impressions))}</b>, <b>${esc(ctr)}</b></span>`);
    }
    if (it.aired && rc.picks7d != null) {
      const pc = rc.picked === "yes" ? "green" : rc.picked === "a little" ? "amber" : "red";
      reachBits.push(`<span>Suggested + Browse by day 7: <b>${esc(fmtCompact(rc.picks7d))}</b> shown <span class="tag ${pc}">${esc(rc.picked === "yes" ? "Picked up" : rc.picked === "a little" ? "A little" : "Not picked up")}</span></span>`);
    } else if (it.aired && it.air) {
      const day7 = new Date(new Date(it.air.slice(0, 10) + "T12:00:00Z").getTime() + 7 * 864e5);
      if (day7 > now) reachBits.push(`<span>Suggested + Browse: read on day 7 (${esc(scoreDate(day7.toISOString().slice(0, 10)))})</span>`);
    }
    if (it.aired && rc.views && rc.views.routes) {
      const parts = Object.entries(rc.views.routes).map(([k, n]) => `${k} ${fmtCompact(n)}`).join(" · ");
      reachBits.push(`<span>Views by route, first ${rc.views.window === "7d" ? "7 days" : "48 h"}: <b>${esc(parts)}</b></span>`);
    }
    if (it.aired && rc.rank) {
      const where = rc.rank.position != null ? `#${rc.rank.position}` : `not in the top ${rc.rank.of || 50}`;
      reachBits.push(`<span>Rank for '${esc(rc.rank.phrase)}' (${esc(scoreDate(rc.rank.at))}): <b>${esc(where)}</b></span>`);
    }
    if (it.aired && rc.searchTerms && (rc.searchTerms.terms || []).length) {
      const terms = rc.searchTerms.terms.slice(0, 5).map(t => t.views != null ? `${t.term} (${fmtCompact(t.views)})` : t.term).join(", ");
      reachBits.push(`<span>Searches that found it: <b>${esc(terms)}</b></span>`);
    }
    const reachLine = reachBits.length ? `<div class="mkt-stats score-reach">${reachBits.join("")}</div>` : "";
    // Ben, 30 Nov: "time stamp these and check them regularly, definitely before launch".
    const below = it.stage === "upcoming" && it.total != null && it.total < scoreBar(it)
      ? `<span class="tag red">Topic below the mark (needs ${esc(scoreBar(it))}/6)</span>` : "";
    const gates = `<div class="flags score-gates">
        ${scoreGate("Search", search, p.search)}
        ${scoreGate("Competition", it.competition != null ? it.competition : "?", p.competition)}
        ${scoreGate("Busy", busy, p.busy)}
        ${it.audience === "english" ? scoreGate("Audience", "English", 2) : it.audience === "other" ? scoreGate("Audience", `not English (${(it.markets || []).join(", ")})`, 0) : ""}
        ${it.gap ? scoreGate("Can rank", `${it.gap.weak} beatable on page one`, it.gap.ok ? 2 : 0) : ""}
        ${it.promise ? scoreGate("Promise", it.promise.ok === true ? "kept" : it.promise.ok === false ? "broken" : "not checked", it.promise.ok === true ? 2 : it.promise.ok === false ? 0 : 1) : ""}
      </div>
      ${scoreFresh(it, now)}`;
    const basis = extra ? `<p class="meta score-basis">${esc(extra)}</p>` : "";
    const scored = it.filmScore && !it.filmScore.calm;
    // A film with both scores leads with them; the topic's own numbers sit in one fold (Ben, 22 Dec: "easier to understand").
    return `<article class="mkt-card score-card">
      <div class="score-head">
        ${scored ? "" : `<span class="score-total ${vcls}" aria-label="Score ${it.total != null ? it.total : "unknown"} out of 6">${it.total != null ? esc(it.total) : "?"}<small>/6</small></span>`}
        <div class="mkt-head">
          <h3 class="mkt-title">${esc(it.film ? it.film + " " : "")}${esc(it.title)}</h3>
          <p class="meta">${esc(it.channelName)} · ${esc(when)} · <span class="${vcls}">${scored ? `Topic ${it.total != null ? esc(it.total) : "?"}/6` : esc(vlabel)}</span></p>
          ${below}
        </div>
      </div>
      ${filmScoreBlock(it, meta)}
      ${waveLine(it)}
      ${scored && !it.aired ? "" : result}
      ${scored ? `<details class="score-numbers" data-disclosure="score-${esc(it.id)}"><summary>The topic's numbers</summary>${gates}${scoreFix(it)}${it.aired ? "" : result}${reachLine}${basis}</details>`
        : `${gates}${scoreFix(it)}${reachLine}${basis ? `<details class="score-numbers" data-disclosure="basis-${esc(it.id)}"><summary>Where these numbers come from</summary>${basis}</details>` : ""}`}
    </article>`;
  }

  // 'Is the score working?' (J6715): films that passed both scores against those that did not, by 14 and 28 days.
  function scoreWorking(w) {
    if (!w || !w.passed) return '<section aria-label="Is the score working"><h2>Is the score working?</h2><p class="meta">No marked film has its 14-day count yet.</p></section>';
    const few = w.tooFew || 5;
    const cell = (s, mark) => s.n ? `<b>${esc(s.reached[String(mark)] || 0)} of ${esc(s.n)}</b>` : "<b>0 films</b>";
    const row = (label, key, mark) => {
      const a = w.passed[key], b = w.notPassed[key];
      const say = a.n < few || b.n < few ? ` <span class="tag">too few films to say</span>` : "";
      return `<span>${esc(label)}: passed ${cell(a, mark)}, not passed ${cell(b, mark)}${say}</span>`;
    };
    return `<section aria-label="Is the score working"><h2>Is the score working?</h2><div class="mkt-panel">
      <p class="meta">Films that passed both scores (8 out of 10 each) against films that did not.</p>
      <div class="mkt-stats">${row("200 views in 14 days", "day14", 200)}</div>
      <details data-disclosure="working-28"><summary>At 28 days</summary><div class="mkt-stats">
        ${row("100 views", "day28", 100)}${row("443 views", "day28", 443)}${row("1,000 views", "day28", 1000)}</div></details>
    </div></section>`;
  }

  function scoreCalibration(c, w) {
    const cal = c || {};
    const by = cal.byVerdict || {};
    const row = v => {
      const r = by[v] || {};
      const [cls, label] = SCORE_VERDICT[v];
      return `<span><b class="${cls}">${esc(label)}</b> ${r.n ? `${esc(r.n)} launch${r.n === 1 ? "" : "es"}, median ${esc(fmtCompact(r.medianImpressions48h))} impressions` : "no launches yet"}</span>`;
    };
    // Does a higher score go with a better result? +1 always, 0 no link, -1 the opposite (Ben, 2 Dec).
    const corr = (field, label) => {
      const r = (cal.correlation || {})[field] || {};
      const n = r.n || 0;
      const val = r.r != null ? `<b>${r.r >= 0 ? "+" : ""}${esc(r.r.toFixed(2))}</b>` : "too few films to say";
      return `<span>${esc(label)}: ${val} (${esc(n)} film${n === 1 ? "" : "s"})</span>`;
    };
    return `${scoreWorking(w)}<section aria-label="Calls at 48 hours">
      <h2>Topic score at 48 hours <span class="n">${esc(cal.n || 0)}</span></h2>
      <div class="mkt-panel">
        <p class="meta">Called right: <b>${esc(cal.asPredicted || 0)} of ${esc(cal.n || 0)}</b> launches with a 48-hour read.</p>
        <div class="mkt-stats">${row("pass")}${row("amber")}${row("fail")}</div>
        <p class="meta">Does a higher score go with a better result? +1 is always, 0 is no link, below 0 is the opposite.</p>
        <div class="mkt-stats">${corr("impressions48h", "Impressions in 48 h")}${corr("views28d", "Views in 28 days")}</div>
        ${cal.note ? `<p class="meta">${esc(cal.note)}</p>` : ""}
      </div>
    </section>`;
  }

  function scorePublishedRow(r) {
    const [vcls] = SCORE_VERDICT[r.verdict] || SCORE_VERDICT.unscored;
    const nums = [
      r.views != null ? `<span><b>${esc(fmtCompact(r.views))}</b> views</span>` : "",
      r.views7d != null ? `<span><b>${esc(fmtCompact(r.views7d))}</b> in first 7 days</span>` : "",
      r.views28d != null ? `<span><b>${esc(fmtCompact(r.views28d))}</b> in first 28 days</span>` : "",
      r.views48h != null ? `<span><b>${esc(fmtCompact(r.views48h))}</b> views in 48 h</span>` : "",
      r.impressions48h != null ? `<span><b>${esc(fmtCompact(r.impressions48h))}</b> impressions in 48 h</span>` : "",
      r.ctr48h != null ? `<span><b>${esc(r.ctr48h)}%</b> click rate</span>` : "",
      r.pending ? `<span>${esc(r.pending)}</span>` : "",
    ].join("");
    const score = r.total != null ? `<span class="tag ${vcls}">Score ${esc(r.total)}/6</span>` : '<span class="tag">Not scored yet</span>';
    return `<article class="mkt-card score-pub">
      <div class="score-head">
        <div class="mkt-head">
          <h3 class="mkt-title">${esc(r.title)}</h3>
          <p class="meta">${esc(r.channelName || r.channel)} · ${esc(scoreDate(r.publishedAt))}</p>
        </div>
        ${score}
      </div>
      ${nums ? `<div class="mkt-stats">${nums}</div>` : ""}
      ${watchLine(r.watching)}
    </article>`;
  }

  // Ben, 3 Dec: "I want to see the next video to go live ... and the ones after that, and the dates"; past films on their
  // own view to see "why a particular film done badly". One row of views; Coming up is the default.
  const SCORE_VIEWS = [["upcoming", "Coming up"], ["making", "Being made"], ["ready", "Ready for a slot"], ["fixable", "Fixable (amber)"],
    ["shelved", "Shelved (fail)"], ["out", "Already out"]];

  function scoreTab(b, now) {
    const sc = (b && b.scorecard) || {};
    const all = Array.isArray(sc.items) ? sc.items : [];
    const items = all.filter(it => scoreCh === "all" || it.channel === scoreCh);
    const byScore = (x, y) => (y.total ?? -1) - (x.total ?? -1) || String(x.air || "9").localeCompare(String(y.air || "9"));
    const byAir = (x, y) => String(x.air).localeCompare(String(y.air)) || String(x.film || "").localeCompare(String(y.film || ""));
    const undated = it => it.stage === "idea" || it.stage === "held";
    const lists = {
      upcoming: items.filter(it => it.stage === "upcoming").sort(byAir),
      making: items.filter(it => it.stage === "making").sort((x, y) => (x.making || 0) - (y.making || 0)),
      ready: items.filter(it => undated(it) && it.verdict === "pass").sort(byScore),
      fixable: items.filter(it => undated(it) && (it.verdict === "amber" || it.verdict === "unscored")).sort(byScore),
      shelved: items.filter(it => undated(it) && it.verdict === "fail").sort(byScore),
      out: items.filter(it => it.stage === "out" || it.stage === "history").sort(byAir).reverse(),
    };
    const view = lists[scoreView] ? scoreView : "upcoming";
    const list = lists[view];
    const chips = SCORE_CH.map(([v, label]) => `<button type="button" data-sc="${esc(v)}" class="${scoreCh === v ? "on" : ""}">${esc(label)}</button>`).join("");
    const viewChips = SCORE_VIEWS.map(([v, label]) =>
      `<button type="button" data-sw="${v}" class="${view === v ? "on" : ""}" aria-pressed="${view === v ? "true" : "false"}">${esc(label)} ${v === "upcoming" ? lists[v].filter(it => it.total != null && it.total >= scoreBar(it)).length : lists[v].length}</button>`).join("");
    // Ben, 3 Dec: "I just need to see a clear view, what video goes out when, and what the score is." Coming up lists
    // only the films that clear their channel's bar; dated films below it sit apart as under review, never as going out.
    const clears = it => it.total != null && it.total >= scoreBar(it);
    const going = view === "upcoming" ? list.filter(clears) : list;
    const review = view === "upcoming" ? list.filter(it => !clears(it)) : [];
    const nextId = view === "upcoming" ? (going[0] || {}).id : "";
    const cards = going.map(it => scoreCard(it, it.id === nextId, now, sc.filmScores)).join("");
    const reviewBlock = review.length ? `
      <section aria-label="Under review">
        <h2>Dated, but the topic is below the mark <span class="n">${review.length}</span></h2>
        <p class="meta">Each is checked again before it airs. It keeps its date only if the Chief says so; otherwise a stronger film takes the slot.</p>
        ${review.map(it => scoreCard(it, false, now, sc.filmScores)).join("")}
      </section>` : "";
    const none = !all.length ? (sc.note || "No scores recorded yet.") : {
      upcoming: "Nothing scored is dated on this channel. Ready for a slot shows the topics that can take a date.",
      making: "No film without a date is being made on this channel.",
      ready: "No 6/6 topic is waiting for a slot. The weekly search research adds new ones on Fridays.",
      fixable: "Nothing is one point short.",
      shelved: "Nothing shelved.",
      out: "No scored video has aired on this channel yet.",
    }[view];
    const intro = {
      upcoming: going.length ? "Films going out, next one first, with the score that cleared the bar." : "No film that clears the bar has a date yet. Ready for a slot shows the 6/6 topics being made next.",
      making: "Films being made with no date yet, in the order we expect to finish them. A new film gets its searches and rivals before its script is recorded.",
      ready: "6/6 topics with no date yet. New ones come from the weekly search research (Fridays); the score decision gives them free dates.",
      fixable: "One point short. Which point is short says the fix: a better-searched name, a narrower angle, or a quieter week. Re-checked, they become Pass or are shelved.",
      shelved: "Not made: the topic fails on searches, rival videos or audience. A film already made stays on hold, never deleted.",
      out: "Aired films: the score at launch against what happened.",
    }[view];
    const pub = (Array.isArray(sc.published) ? sc.published : []).filter(r => scoreCh === "all" || r.channel === scoreCh);
    const outExtras = view !== "out" ? "" : `
      <details class="score-published">
        <summary>Every published long with its numbers <span class="n">${pub.length}</span></summary>
        ${pub.length ? pub.map(scorePublishedRow).join("") : '<p class="empty">No published long videos with numbers on this channel yet.</p>'}
      </details>
      ${scoreCh === "all" || scoreCh === "ww2" ? filmRecords(sc.filmScores) : ""}
      ${scoreCalibration(sc.calibration, sc.working)}`;
    return `<div class="top"><h1>Score</h1></div>
      <p class="meta"><b>Two scores out of 10, on every channel.</b> The first marks the topic, the title and the thumbnail. The second marks the finished film. Each needs 8 out of 10, and every film must show its subject in the first 3 seconds and name it in the first 10. Anything weak is listed on the card, so it can be fixed before the film goes live.${(sc.filmScores || {}).provisional ? " The pass marks are still being tested." : ""}</p>
      <details class="score-numbers" data-disclosure="score-how"><summary>How a topic is scored</summary><p class="meta"><b class="green">Pass 6/6</b> goes ahead. <b class="amber">Amber</b> is one point short and can often be fixed. <b class="red">Fail</b> is shelved. New topics need 6/6 on every channel; Orbit and History of Science keep a finished film's date at 4/6 or better. Scores are re-checked every Monday, and 7 days, 2 days and on the morning before air.</p></details>
      <div class="chips mkt-chips" role="group" aria-label="Filter by channel">${chips}</div>
      <div class="chips mkt-chips" role="group" aria-label="View">${viewChips}</div>
      <section aria-label="${esc((SCORE_VIEWS.find(([v]) => v === view) || [])[1] || "")}">
        <p class="meta">${intro}</p>
        ${cards || `<p class="empty">${esc(none)}</p>`}
      </section>${reviewBlock}${outExtras}`;
  }

  // Topics (Ben, 30 Nov 2026: fewer tabs): the Score and Market views behind one tab.
  function topicsTab(b, now) {
    const chips = TOPIC_VIEWS.map(([v, label]) => `<button type="button" data-tv="${v}" class="${topicsView === v ? "on" : ""}" aria-pressed="${topicsView === v ? "true" : "false"}">${esc(label)}</button>`).join("");
    return `<div class="chips topics-chips" role="group" aria-label="Topics view">${chips}</div>${topicsView === "market" ? market(b) : scoreTab(b, now)}`;
  }

  function renderTab(tab, b, now) {
    if (!b || !b.tracker) return '<p class="empty">Loading the studio…</p>';
    return ({ overview, videos, review, agents, schedule: scheduleTab, market, score: scoreTab, topics: topicsTab }[tab] || overview)(b, now);
  }

  function renderView(b, tab, now, opts) {
    opts = opts || {};
    const ready = b && b.tracker;
    const body = opts.uatKey && ready ? uat(b, opts.uatKey)
      : opts.videoKey && ready ? detail(b, opts.videoKey)
      : opts.hash === "#plan" && ready ? planPage(b)
      : opts.hash === "#firstday" && ready ? firstDayPage(b)
      : opts.hash === "#channels" && ready ? channelsPage(b)
      : tab === "agents" && opts.jobId && ready ? jobPage(b, opts.jobId, now)
      : renderTab(tab, b, now);
    return urgentBannerHtml(b) + body;
  }

  function current() {
    const t = (location.hash || "").replace("#", "");
    if (t.startsWith("uat=")) return "review";
    if (t.startsWith("v=")) return "videos";
    const tab=t.split("&")[0];
    if (tab === "market" || tab === "score") { topicsView = tab; return "topics"; }
    return TABS.some(([id]) => id === tab) ? tab : "overview";
  }
  const uatKey = () => { const m = (location.hash || "").match(/^#uat=(.+)$/); return m ? decodeURIComponent(m[1]) : ""; };
  const videoKey = () => { const m = (location.hash || "").match(/^#v=(.+)$/); return m ? decodeURIComponent(m[1]) : ""; };

  function render() {
    document.querySelectorAll('details[data-disclosure]').forEach(el => disclosureState.set(el.dataset.disclosure,el.open));
    const focused = document.activeElement;
    const focusStage = focused && focused.tagName === 'SUMMARY' && focused.parentElement.dataset.stage;
    const focusId = focused && focused.id;
    if (board) ensureVideosLanding(board);
    const tab = current(), now = Date.now();
    const key = uatKey();
    const vk = videoKey();
    const nextView = renderView(board, tab, now, { uatKey: key, videoKey: vk, hash: location.hash, jobId: selectedJob() });
    const view=document.getElementById("view");
    if (renderedView!==nextView) { view.innerHTML=nextView; renderedView=nextView; }
    const waiting = board ? forBen(((board.tracker || {}).videos) || []).length : 0;
    const nextNav = TABS.map(([id, label, icon]) =>
      `<a id="tab-${id}" href="#${id}" ${id===tab?'aria-current="page"':''} class="${id === tab ? "on" : ""}"><span class="ic">${icon}</span>${label}${id === "review" && waiting ? `<em>${waiting}</em>` : ""}</a>`).join("");
    if (nextNav!==renderedNav) { document.getElementById("nav").innerHTML=nextNav; renderedNav=nextNav; }
    const byKey = k => (((board || {}).tracker || {}).videos || []).find(v => v.key === k);
    const notes = document.getElementById("uat-notes");
    document.querySelectorAll("[data-ok]").forEach(btn => btn.onclick = () => {
      const v = byKey(btn.dataset.ok); if (!v) return;
      sendTick(v, "ok"); location.hash = "#review";
    });
    document.querySelectorAll("[data-chg]").forEach(btn => btn.onclick = () => {
      const v = byKey(btn.dataset.chg); if (!v) return;
      const raw = notes ? notes.value.trim() : "";
      if (!raw) { if (notes) { notes.focus(); toast("Add a note first: what should change?", true); } else openChanges(v); return; }
      sendTick(v, "change", raw); location.hash = "#review";
    });
    document.querySelectorAll("[data-stamp]").forEach(btn => btn.onclick = () => {
      const vid = document.getElementById("uat-video"); if (!vid || !notes) return;
      vid.pause();
      notes.value = (notes.value && !notes.value.endsWith("\n") ? notes.value + "\n" : notes.value) + stamp(vid.currentTime) + " ";
      notes.focus();
    });
    document.querySelectorAll('details[data-disclosure]').forEach(el => {
      if (disclosureState.has(el.dataset.disclosure)) el.open=disclosureState.get(el.dataset.disclosure);
    });
    if (focusId) document.getElementById(focusId)?.focus({preventScroll:true});
    else if (focusStage) document.querySelector(`details[data-stage="${focusStage}"]>summary`)?.focus({preventScroll:true});
    document.querySelectorAll('[data-open-stage]').forEach(button => button.onclick = () => {
      const card = [...document.querySelectorAll('details[data-stage]')].find(el => el.dataset.stage === button.dataset.openStage);
      if (!card) return;
      card.open = true;
      const saved = expandedStages.get(card.dataset.video) || new Set();
      saved.add(card.dataset.stage); expandedStages.set(card.dataset.video, saved);
      card.querySelector('summary')?.focus({preventScroll:true});
      card.scrollIntoView({block:'start', behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
    });
    const sortControl = document.getElementById('video-sort');
    if (sortControl) sortControl.onchange = () => { videoSort=sortControl.value; render(); };
    document.querySelectorAll('details[data-stage]').forEach(el => el.addEventListener('toggle', () => {
      const key=el.dataset.video;
      if (!expandedStages.has(key)) expandedStages.set(key,new Set([...document.querySelectorAll('details[data-stage][open]')].map(x=>x.dataset.stage)));
      const saved=expandedStages.get(key); if(el.open) saved.add(el.dataset.stage); else saved.delete(el.dataset.stage);
    }));
    document.querySelectorAll("[data-seg]").forEach(btn => btn.onclick = () => {
      videosLaneChosen = true;
      seg = seg === btn.dataset.seg ? "all" : btn.dataset.seg;
      render();
    });
    document.querySelectorAll(".chips button").forEach(btn => btn.onclick = () => {
      if (btn.dataset.tv) topicsView = btn.dataset.tv;
      else if (btn.dataset.sw) scoreView = btn.dataset.sw;
      else if (btn.dataset.sc) { scoreCh = btn.dataset.sc; scoreView = "upcoming"; }
      else if (btn.dataset.mf === "niche") marketNiche = btn.dataset.v;
      else if (btn.dataset.mf === "fmt") marketFormat = btn.dataset.v;
      else if (btn.dataset.f === "ch") filterCh = btn.dataset.v;
      else filterType = filterType === btn.dataset.v ? "all" : btn.dataset.v;
      render();
    });
    // Jump links sit inside <summary>; stopPropagation so expand/collapse stays on the chevron/row tap.
    document.querySelectorAll("a.p24-videos-jump").forEach(a => {
      a.addEventListener("click", e => { e.stopPropagation(); });
    });
    const focusFilm = videosFocusFromHash();
    if (tab === "videos" && focusFilm && !vk) {
      const target = [...document.querySelectorAll("a.row[data-film-key], a.row[data-video-key]")].find(el => {
        const film = el.getAttribute("data-film-key") || "";
        const video = el.getAttribute("data-video-key") || "";
        return film === focusFilm || video === focusFilm || video.startsWith(focusFilm + ":")
          || p24InFocus(video, new Set([focusFilm])) || p24InFocus(film, new Set([focusFilm]));
      });
      if (target) requestAnimationFrame(() => {
        target.scrollIntoView({ block: "center", behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" });
        target.classList.add("is-focus");
      });
    }
  }

  async function poll() {
    try {
      let sha = "";
      try {
        const g = window.__boardUpdates ? null : await refFetch();
        if (g && g.ok) {
          sha = ((await g.json()).object || {}).sha || "";
          if (sha && sha === lastSha && board) {
            if (!uatKey() || !document.getElementById("uat-notes")) render();
            return;
          }
        }
      } catch (e) { if (e && e.signIn) throw e; }
      const r = await boardFetch(sha);
      if (!r.ok) throw new Error("Board unavailable");
      const incoming=await r.json();
      if (!incoming || !incoming.tracker || !Array.isArray(incoming.tracker.videos)) throw new Error("Invalid board data");
      board = incoming;
      board.tracker.videos=board.tracker.videos.map(normalizeCut);
      if (sha) lastSha = sha;
      try { const mb = await elsewhere(own("f=macbook", "no-store"), () => fetch(MACBOOK + "?t=" + Date.now(), { cache: "no-store" })); macbook = mb.ok ? await mb.json() : null; } catch (e) {}
      if (!uatKey() || !document.getElementById("uat-notes")) render();  // never wipe notes or the player mid-review
    } catch (e) {
      if (!board) { renderedView=""; document.getElementById("view").innerHTML = '<p class="empty" role="status">' + (e && e.signIn ? SIGN_IN : "Could not load the studio data. Retrying automatically.") + '</p>'; }
    }
  }

  // STUDIO_APP_TEST_HOOK
  // Scroll the app-shell main pane (Ben, 6 Nov ~23:55: tab bar is a flex footer, not position:fixed).
  function scrollAppTop() {
    const pane=document.getElementById("view");
    if(pane&&typeof pane.scrollTo==="function") pane.scrollTo(0,0);
    else if(pane) pane.scrollTop=0;
    else window.scrollTo(0,0);
  }
  window.addEventListener("hashchange", () => {
    if(location.hash==="#videos&view=producing") {filterCh="all";filterType="all";seg="all";videosLaneChosen=true;}
    // Explicit lane in the hash counts as a chosen deep link for this visit.
    if (videosLaneFromHash()) videosLaneChosen = true;
    render(); scrollAppTop();
  });
  render();
  poll();
  setInterval(poll, 60 * 1000);
  // One read of /api/checks per load renews Ben's sign-in cookie (400 days) and upgrades a phone that still has the
  // old key to the cookie. The retired board page did this every minute; once a load is enough.
  try { const key = boardKey(); fetch("/api/checks?t=" + Date.now(), { cache: "no-store", credentials: "same-origin", headers: key ? { "x-board-key": key } : {} }).catch(() => {}); } catch (e) {}
  document.addEventListener("visibilitychange", () => { if (!document.hidden) poll(); });
})();
