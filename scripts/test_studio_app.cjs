// Studio app (05_Analytics/kanban/board_site/studio_app.js): Ben's review queue is finished videos only, progress is
// reported steps only, the schedule has one row per slot, and every tab renders from a real board.json.
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path');
const source = fs.readFileSync(path.join(__dirname, '../05_Analytics/kanban/board_site/studio_app.js'), 'utf8');
const hook = '  // STUDIO_APP_TEST_HOOK';
assert(source.includes(hook), 'studio_app.js keeps its test hook');
const context = {Date, Intl, URLSearchParams, console, location: {hash: ''}, document: {getElementById: () => ({})}, window: {}};
vm.createContext(context);
vm.runInContext(source.slice(0, source.indexOf(hook)) + `
  globalThis.test = {scorecardSection,scoreTab,scoreCard,setScoreCh:c=>{scoreCh=c||'all';},setScoreView:v=>{scoreView=v||'upcoming';},market,marketPatternsCard,marketBreakoutCard,setMarketFilter:(n,f)=>{marketNiche=n||'all';marketFormat=f||'all';},planOverview,stuckModel,stuckSection,slotsText,urgentBannerHtml,renderView,fieldOrderCard,agentReason,parseWeeklyReset,normalizeCut,kind,unconfirmedCut,reviewQueueInfo,activityVideoContext,stageExplanation, stageExplanationHtml, milestoneCard, blockerJobs, blockerModel, blockerGuide, blockerReason, currentStageCard, videoProductionRow, activityCard, recordedTaskProgress, overviewModel, scheduledThisWeek, uniqueVideos, producingVideos, weekDates, progressStats, currentProduction, stageView, forecastView, sortVideos, videoUpdated, conciseEvidence, uatOutlook, milestoneProgress, productionDetail, renderTab, summary, schedule, progressOf, forBen, stage, tickDoc, canTick, uat, agentLight, readiness, videoGroups, videoLane, listingLine, isScheduledNotPublic, isQa, needsBenWatch, doing, detail, etaOf, etaText, macbookState, meterless, poolMeter, jobGroups, inProgress, thumb, overview, forecastLine, machinesCard, qWhen, p24FilmCard, p24FilmHasActiveWork, p24MergeFilms, workingOnNow, last24Section, p24Totals, p24HydrateFilmItems, p24SortFilmItems, videoHasActiveWork, partitionProgressVideos, videoFilmKey, videoProgressDelta, VIDEO_LANE_COPY, videosHashParams, videosLaneFromHash, videosFocusFromHash, videosJumpHref, defaultVideosLane, ensureVideosLanding, channelsSection, channelsPage, channelCard, channelLight, channelFacts, firstDayCard, firstDaySection, firstDayPage, firstDayNext, planCard, planSection, planPage, jobPage, jobRow, jobPlain, jobWaiting, jobQueueLine, jobStateLine, agentQueue, jobCard, agents, setBoard: b => { board = b; }, setSeg: s => { seg = s; videosLaneChosen = true; }, resetVideosLanding: () => { videosLaneChosen = false; videosLandingApplied = false; seg = 'all'; }, getSeg: () => seg};
})();`, context);
const t = context.test;
const NOW = Date.parse('2026-10-28T20:00:00Z');
const v = (o) => Object.assign({key: 'OWB:001', channel: 'OWB', number: '001', title: 'T', type: 'long', lane: 'progress', jobs: [], youtube: null, air: ''}, o);

// Review is Ben's finished videos only.
const vs = [v({key: 'a', lane: 'ready', readyFor: 'Ben', watch: {url: 'https://x/api/watch?v=a'}}), v({key: 'b', lane: 'ready', readyFor: 'Chief'}), v({key: 'c'}),
  v({key: 'd', lane: 'ready', readyFor: 'Ben'})];  // d: no video attached yet, so not shown to Ben
assert.deepEqual(t.forBen(vs).map(x => x.key), ['a']);
assert.equal(t.videoLane(vs[1]), 'qa', 'Chief-ready is agent QA, not a Ben blocker');
assert.equal(t.stage(vs[1]), 'In review');

// Progress comes from a job working now, never a parked or estimated one.
assert.equal(t.progressOf(v({jobs: [{status: 'blocked', progress: {step: 3, of: 3}}]})), null);
assert.deepEqual(JSON.parse(JSON.stringify(t.progressOf(v({jobs: [{status: 'claimed', progress: {step: 2, of: 5}}]})))), {step: 2, of: 5});

// One row per slot: an approved swap record and the Short on YouTube share 11:30; the YouTube one stays.
const at = '2026-10-29T11:30:00Z';
const rows = t.schedule([v({key: 'OWB:OK:J1', type: 'short', youtube: {state: 'scheduled', publishAt: at}}),
  v({key: 'OWB:023:S', type: 'short', youtube: {state: 'scheduled', publishAt: at, videoId: 'abcdefghijk'}}),
  v({key: 'HOS:010', channel: 'HOS', air: '2026-12-03'}),
  v({key: 'old', youtube: {state: 'live', privacy: 'public', publishAt: '2026-10-01T11:30:00Z'}})], NOW);
assert.deepEqual(rows.map(r => r.v.key), ['OWB:023:S', 'HOS:010']);
assert.equal(rows[1].scheduled, false, 'a planned air date is not shown as scheduled');

// Health: the Mac mini quiet past 75 min reads red.
const quiet = t.summary({tracker: {videos: []}, models: {checkedAt: '2026-10-28T17:00:00Z', models: []}}, NOW);
assert.equal(quiet.health[0], 'red');

// Every tab renders from a real board.json and escapes the data.
const board = JSON.parse(fs.readFileSync(path.join(__dirname, 'fixtures', 'ai_board.json'), 'utf8'));
board.tracker = {videos: [v({key: 'OWB:019', title: 'Andromeda <script>', lane: 'ready', readyFor: 'Ben',
  watch: {url: 'https://example.com/w', version: 'v06'}})]};
board.owb = {jobs: [{id: 'J1', status: 'claimed', by: 'gemini', title: 'Credit readings', plain: 'Reading how many credits are left'}], day: {doneToday: 4}};
for (const tab of ['overview', 'videos', 'review', 'agents', 'schedule']) {
  const html = t.renderTab(tab, board, NOW);
  assert(!html.includes('<script>'), `${tab} escapes text`);
  assert(html.length > 200, `${tab} renders`);
}
const review = t.renderTab('review', board, NOW);
assert(review.includes('#uat=OWB%3A019') && review.includes('Watch &amp; review v06') || review.includes('Watch & review v06'), 'a review card opens the UAT screen');
assert(review.includes('class="seg two"') && review.includes('<span>Needs your review</span>') && review.includes('<span>Reviewed</span>'), 'Review shows two matching count chips');
assert(/seg two[\s\S]*Needs your review[\s\S]*Reviewed[\s\S]*<section>[\s\S]*Needs your review[\s\S]*reviewed-fold[\s\S]*open/.test(review), 'Review chips sit above both list sections; reviewed history stays accessible');
assert(!review.includes('data-seg='), 'Review chips are not lane filters');
assert(t.renderTab('agents', board, NOW).includes('Working on: reading how many credits are left'), 'an agent row says what the agent is doing, not a job number and title');
assert(t.renderTab('overview', null, NOW).includes('Loading'));
// Ben's tick from the hub is the same document /board sends (tracker_app.js approve / openChangesModal).
const ok = t.tickDoc(v({key: 'OWB:029:S:abc', version: 'v04', ask: {job: 'J0961', what: 'swap'}}), 'ok');
assert.deepEqual([ok.film, ok.version, ok.verdict, ok.fixes.length, ok.note, ok.job, ok.what], ['OWB:029', 'v04', 'ok', 0, '', 'J0961', 'swap']);
const chg = t.tickDoc(v({version: 'v06'}), 'change', '0:38 text does not match the VO\nending too quiet');
assert.deepEqual(JSON.parse(JSON.stringify(chg.fixes)), [{t: '0:38', text: 'text does not match the VO'}, {t: '', text: 'ending too quiet'}]);
assert.equal(chg.note, '0:38 text does not match the VO\nending too quiet');
// Buttons where /board shows them: a long, or a Short with an ask; other Shorts open on the board.
assert(t.canTick(v({})) && t.canTick(v({type: 'short', ask: {job: 'J1'}})) && !t.canTick(v({type: 'short'})));
// UAT screen: a streamable cut plays in the page with a timestamp button; Approve and Request changes are there.
const stream = t.uat(board, 'OWB:019');
assert(!stream.includes('<video'), 'an https link that is not a stream opens outside the page');
board.tracker.videos[0].watch = {url: 'https://board.example/api/watch?v=x', version: 'v06', kind: 'stream'};
const play = t.uat(board, 'OWB:019');
assert(play.includes('<video id="uat-video"') && play.includes('data-stamp') && play.includes('data-ok="OWB:019"') && play.includes('data-chg="OWB:019"'));
board.tracker.videos[0].watch = {url: 'shareddocuments:///x.mp4', version: 'v06', kind: 'files', source: 'iCloud Drive'};
assert(t.uat(board, 'OWB:019').includes('Open v06 in iCloud Drive'), 'an iCloud file opens in Files');
assert(t.uat(board, 'nope').includes('waiting for review any more'));

// Agents: green means working (or the Chief coordinating), amber idle, red out.
assert.deepEqual([...t.agentLight('codex', 1, 'green', false)], ['green', 'Working']);
assert.deepEqual([...t.agentLight('claude', 0, 'green', false)], ['amber', 'Idle'], 'a ready agent with no job is not green');
assert.deepEqual([...t.agentLight('chief', 0, 'green', true)], ['green', 'Coordinating']);
assert.deepEqual([...t.agentLight('cursor', 1, 'red', false)], ['red', 'Out']);

// Videos: nine exclusive lanes (Ben, 7 Nov 2026). Later stages win; only UAT needs Ben.
const g = t.videoGroups([v({key: 'w', jobs: [{status: 'claimed', by: 'codex', title: 'cut', progress: {step: 3, of: 5}}]}), v({key: 'q'}), v({key: 'b', lane: 'upcoming'})]);
assert.deepEqual([g.progress[0].key, g.todo[0].key, g.backlog[0].key], ['w', 'q', 'b']);
assert(t.doing(g.progress[0]).includes('Codex · cut') && t.doing(g.progress[0]).includes('<b>60%</b> · 3 of 5'), 'the working card says who, what, and the reported step as a percentage');
// UAT OK → Passed (ready to schedule); UAT notes → In progress (not UAT, not Passed).
const passedCut = v({key: 'ok', lane: 'approved', listing: {complete: true, missing: [], status: 'Ready to upload'}});
const uatCut = v({key: 'watch', lane: 'ready', readyFor: 'Ben', watch: {url: 'https://x/api/watch?v=watch', version: 'v02'}});
const notesCut = v({key: 'fix', lane: 'changes', version: 'v02', checkId: 'fix', check: {verdict: 'change', version: 'v02', handled: false}});
assert.equal(t.videoLane(passedCut), 'passed');
assert.equal(t.stage(passedCut), 'Ready to upload');
assert.equal(t.listingLine(passedCut) || t.stage(passedCut), 'Ready to upload');
assert.equal(t.videoLane(uatCut), 'uat');
assert.equal(t.stage(uatCut), 'Ready for you');
assert.equal(t.videoLane(notesCut), 'progress');
assert.equal(t.stage(notesCut), 'Fixing your changes');
assert.deepEqual(t.videoGroups([passedCut, uatCut, notesCut]).uat.map(x => x.key), ['watch']);
assert.deepEqual(t.videoGroups([passedCut, uatCut, notesCut]).passed.map(x => x.key), ['ok']);
assert.deepEqual(t.videoGroups([passedCut, uatCut, notesCut]).progress.map(x => x.key), ['fix']);
// Scheduled needs a real publishAt; approved without one stays Passed (never invent a date).
assert.equal(t.videoLane(v({key: 'sched-no-at', lane: 'approved', youtube: {state: 'scheduled'}})), 'passed');
assert.equal(t.videoLane(v({key: 'sched-at', lane: 'approved', youtube: {state: 'scheduled', publishAt: '2026-11-12T18:00:00Z'}})), 'scheduled');
assert.equal(t.stage(v({key: 'sched-at', lane: 'approved', youtube: {state: 'scheduled', publishAtLondon: 'Wed 12 Nov 18:00'}})), 'Scheduled for Wed 12 Nov 18:00 London');
// QA is agent-owned; Passed with a live upload job stays Passed (ready to schedule).
assert.equal(t.videoLane(v({key: 'chief-qa', lane: 'ready', readyFor: 'Chief'})), 'qa');
assert.equal(t.videoLane(v({key: 'pass-up', lane: 'approved', jobs: [{status: 'claimed', by: 'cursor', title: 'Upload 032', kind: 'studio'}]})), 'passed');
const videosHtml = t.renderTab('videos', {tracker: {videos: [passedCut, uatCut, notesCut]}}, NOW);
assert(videosHtml.includes('Only UAT needs you') && videosHtml.includes('Passed') && videosHtml.includes('ready to schedule'), 'Videos copy names the UAT → Passed loop');
assert(videosHtml.includes('Needs your review') && videosHtml.includes('Watch &amp; review') || videosHtml.includes('Watch & review'), 'UAT lane cards feel like they need Ben');
// Nine lane chips in locked 3×3 order (count above label); no wrapping "All" tile.
const laneChipOrder = [...videosHtml.matchAll(/data-seg="([^"]+)"/g)].map(m => m[1]);
assert.deepEqual(laneChipOrder, ['backlog', 'todo', 'progress', 'qa', 'uat', 'passed', 'scheduled', 'live', 'postlive'], 'Videos lane chips stay in locked 3×3 order');
assert(videosHtml.includes('<b>') && videosHtml.includes('<span>Backlog</span>'), 'lane chips keep big counts above labels');
assert(!/To do[\s\S]*Needs your review/.test(videosHtml) || videosHtml.includes('UAT'), 'Ben review CTA sits in UAT');
assert(!videosHtml.includes('An agent is on it'), 'In progress blurb no longer claims every card has an agent on it');
assert(t.VIDEO_LANE_COPY.progress.blurb.includes('Working now first'), 'In progress helper names Working now first');

// Videos → In progress: claimed work first + Overview green pulse; waiting stays in-lane below (Ben, 7 Nov 2026).
const waitingCut = v({key: 'HOS:011', channel: 'HOS', number: '011', title: 'Anesthesia: The Day Surgery Stopped Hurting',
  jobs: [{id: 'Jwait', status: 'open', title: 'Voice'}],
  production: {milestones: [{id:'topic',state:'done'},{id:'script',state:'done'},{id:'sources',state:'done'},{id:'vo',state:'open'},{id:'shots',state:'todo'},{id:'picture',state:'todo'},{id:'edit',state:'todo'},{id:'thumbs',state:'todo'},{id:'qa',state:'todo'}],
    eta: {state:'estimated', lowerMinutes: 4000, upperMinutes: 5000, confidence: 'medium'}}});
const workingCut = v({key: 'OWB:034', channel: 'OWB', number: '034', title: 'What Would Happen If You Landed On Pluto',
  jobs: [{id: 'Jlive', status: 'claimed', by: 'codex', title: '034 picture harvest', remaining_action: 'harvest plates'}],
  production: {milestones: [{id:'topic',state:'done'},{id:'script',state:'done'},{id:'sources',state:'done'},{id:'vo',state:'done'},{id:'shots',state:'done'},{id:'picture',state:'open'},{id:'edit',state:'todo'},{id:'thumbs',state:'todo'},{id:'qa',state:'todo'}],
    eta: {state:'estimated', lowerMinutes: 9000, upperMinutes: 11000, confidence: 'medium'}}});
assert.equal(t.videoLane(waitingCut), 'progress');
assert.equal(t.videoLane(workingCut), 'progress');
assert(t.videoHasActiveWork(workingCut) && !t.videoHasActiveWork(waitingCut), 'active-work signal is claimed only');
assert.deepEqual(t.partitionProgressVideos([waitingCut, workingCut]).working.map(x => x.key), ['OWB:034']);
assert.deepEqual(t.partitionProgressVideos([waitingCut, workingCut]).waiting.map(x => x.key), ['HOS:011']);
t.setSeg('progress');
const progressBoard = {
  tracker: {videos: [waitingCut, workingCut]},
  progress24h: {hours: 24, films: [{film: 'OWB:034', title: 'Pluto', from: 33, to: 44, items: [{id: 'Jlive', status: 'claimed'}]}], moved: []},
  owb: {jobs: [{id: 'Jlive', status: 'claimed', by: 'codex', film: '034', repo: 'owb', title: '034 picture harvest'}]},
};
const progressHtml = t.renderTab('videos', progressBoard, NOW);
const workingHead = progressHtml.indexOf('class="lane-sub">Working now');
const waitingHead = progressHtml.indexOf('class="lane-sub">Waiting');
assert(workingHead >= 0 && waitingHead >= 0, 'In progress splits Working now and Waiting subheads');
assert(workingHead < waitingHead, 'Working now section precedes Waiting');
assert(progressHtml.indexOf('Pluto') < progressHtml.indexOf('Anesthesia'),
  'claimed cut renders before waiting cut even when waiting has nearer UAT');
assert(/data-seg="progress"[^>]*>\s*<b>2<\/b>/.test(progressHtml), 'In progress chip count still includes waiting items');
const workingRow = t.videoProductionRow(workingCut, NOW, progressBoard);
const waitingRow = t.videoProductionRow(waitingCut, NOW, progressBoard);
assert(workingRow.includes('p24-working-dot') && workingRow.includes('is-working') && workingRow.includes('Working now'),
  'claimed cut reuses Overview working-now visual');
assert(workingRow.includes('33% → 44%') && workingRow.includes('p24-delta'),
  'claimed cut can show live film progress delta from progress24h');
assert(!waitingRow.includes('p24-working-dot') && !waitingRow.includes('is-working'),
  'waiting cut does not impersonate live work');
assert(progressHtml.includes('Nobody is working on these right now'), 'waiting group is labeled so it cannot look like live work');
t.setSeg('all');

// Claimed work must not be parked in QA by a sibling review/QA/Chief job (Ben, 7 Nov 2026 ~13:30).
const claimedPlusBlockedChief = v({
  key: 'OWB:031', channel: 'OWB', number: '031', title: 'What Happens When Earths Magnetic Field Flips',
  jobs: [
    {id: 'J2141', status: 'claimed', by: 'macbook', kind: 'assembly', title: '031 assembly'},
    {id: 'J1754', status: 'blocked', waitKind: 'blocker', kind: 'chief', title: 'Chief: review workflow handoff'},
  ],
});
const claimedReviewOnly = v({
  key: 'OWB:034', channel: 'OWB', number: '034', title: 'Why Plutos Frozen Heart Has Zero Craters',
  jobs: [{id: 'J2361', status: 'claimed', by: 'gemini', kind: 'review', title: '034 shot-list KEEP'}],
});
const openQaNoClaim = v({
  key: 'OWB:qa-only', channel: 'OWB', number: '099', title: 'QA only film',
  jobs: [{id: 'Jqa', status: 'open', kind: 'review', title: 'Frame review'}],
});
const blockedChiefNoClaim = v({
  key: 'OWB:chief-only', channel: 'OWB', number: '098', title: 'Blocked chief only',
  jobs: [{id: 'Jchief', status: 'blocked', kind: 'chief', title: 'Chief PASS'}],
});
assert.equal(t.videoLane(claimedPlusBlockedChief), 'progress',
  'claimed assembly + blocked chief sibling → In progress, not QA');
assert.equal(t.videoLane(claimedReviewOnly), 'progress',
  'claimed review itself → In progress / Working now');
assert.equal(t.videoLane(openQaNoClaim), 'qa',
  'open QA with no claim stays QA');
assert.equal(t.videoLane(blockedChiefNoClaim), 'qa',
  'blocked Chief with no claim stays QA');
assert(t.videoHasActiveWork(claimedPlusBlockedChief) && t.videoHasActiveWork(claimedReviewOnly),
  'both claimed shapes count as Working now');
assert(!t.videoHasActiveWork(openQaNoClaim) && !t.videoHasActiveWork(blockedChiefNoClaim),
  'unclaimed QA/Chief do not get the Working now pulse');
assert.equal(t.videoLane(waitingCut), 'progress', 'waiting In progress cards stay in progress');
assert(!t.videoHasActiveWork(waitingCut), 'waiting cut still has no claimed pulse');
t.setSeg('progress');
const claimedQaBoard = {
  tracker: {videos: [waitingCut, claimedPlusBlockedChief, claimedReviewOnly, openQaNoClaim, blockedChiefNoClaim]},
};
const claimedQaHtml = t.renderTab('videos', claimedQaBoard, NOW);
assert(claimedQaHtml.includes('class="lane-sub">Working now'),
  'Working now heading appears when claimed films are in In progress');
assert(claimedQaHtml.indexOf('Magnetic Field') >= 0 && claimedQaHtml.indexOf('Pluto') >= 0,
  'claimed Magnetic Field and Pluto render under In progress');
assert(!claimedQaHtml.includes('QA only film') && !claimedQaHtml.includes('Blocked chief only'),
  'unclaimed QA/Chief films stay out of the In progress render');
const claimedAssemblyRow = t.videoProductionRow(claimedPlusBlockedChief, NOW, claimedQaBoard);
const claimedReviewRow = t.videoProductionRow(claimedReviewOnly, NOW, claimedQaBoard);
assert(claimedAssemblyRow.includes('p24-working-dot') && claimedAssemblyRow.includes('is-working'),
  'claimed + blocked chief still shows green pulse');
assert(claimedReviewRow.includes('p24-working-dot') && claimedReviewRow.includes('is-working'),
  'claimed review shows green pulse as Working now');
t.setSeg('qa');
const qaOnlyHtml = t.renderTab('videos', claimedQaBoard, NOW);
assert(qaOnlyHtml.includes('QA only film') && qaOnlyHtml.includes('Blocked chief only'),
  'unclaimed QA/Chief still surface in the QA lane');
assert(!qaOnlyHtml.includes('Magnetic Field') && !qaOnlyHtml.includes('Why Plutos Frozen Heart'),
  'claimed films are not dumped into QA');
t.setSeg('all');

// Smarter Videos landing + Overview → Videos jump (Ben, 7 Nov 2026 follow-up).
assert.equal(t.videosJumpHref('OWB:034'), '#videos&lane=progress&focus=OWB%3A034');
assert.equal(t.videosJumpHref(''), '#videos&lane=progress');
const jumpCard = t.p24FilmCard({
  film: 'OWB:034', title: 'Pluto', from: 33, to: 44,
  items: [{id: 'Jlive', status: 'claimed', title: '034 harvest'}],
});
assert(jumpCard.includes('p24-videos-jump') && jumpCard.includes('See on Videos'),
  'Working on now cards expose an explicit Videos jump');
assert(jumpCard.includes('href="#videos&amp;lane=progress&amp;focus=OWB%3A034"')
  || jumpCard.includes('href="#videos&lane=progress&focus=OWB%3A034"'),
  'Videos jump uses lane=progress and the live film key');
assert(jumpCard.includes('p24-check-fold') && jumpCard.includes('p24-film-summary'),
  'Videos jump does not replace the expandable checklist');
const shortJump = t.p24FilmCard({
  film: 'OWB:029:S:heiGCnGKTkE', title: 'How Bright Will Betelgeuse Get When It Explodes?',
  items: [{id: 'J2311', status: 'claimed'}],
});
assert(shortJump.includes('focus=OWB%3A029') && !shortJump.includes('heiGCnGKTkE'),
  'Short jump uses the parent film key, not the YouTube id');
assert.equal(t.defaultVideosLane({tracker: {videos: [uatCut]}}), 'uat', 'Videos lands on UAT when Ben has a watch');
assert.equal(t.defaultVideosLane({tracker: {videos: [waitingCut, workingCut]}}), 'progress',
  'Videos lands on In progress when UAT is empty');
t.resetVideosLanding();
context.location.hash = '#videos';
t.ensureVideosLanding({tracker: {videos: [uatCut, waitingCut]}});
assert.equal(t.getSeg(), 'uat', 'opening Videos with no lane lands on UAT when needed');
t.ensureVideosLanding({tracker: {videos: [waitingCut]}});
assert.equal(t.getSeg(), 'uat', 'smart landing does not flip again after the first apply');
t.resetVideosLanding();
context.location.hash = '#videos';
t.ensureVideosLanding({tracker: {videos: [waitingCut, workingCut]}});
assert.equal(t.getSeg(), 'progress', 'opening Videos with empty UAT lands on In progress');
t.setSeg('backlog');
context.location.hash = '#videos';
t.ensureVideosLanding({tracker: {videos: [uatCut]}});
assert.equal(t.getSeg(), 'backlog', 'a chip Ben already tapped is not overridden');
t.resetVideosLanding();
context.location.hash = '#videos&lane=progress&focus=OWB:034';
assert.equal(t.videosLaneFromHash(), 'progress');
assert.equal(t.videosFocusFromHash(), 'OWB:034');
t.ensureVideosLanding({tracker: {videos: [uatCut]}});
assert.equal(t.getSeg(), 'progress', 'explicit lane deep link wins over UAT default');
const focusedRow = t.videoProductionRow(workingCut, NOW, progressBoard);
context.location.hash = '#videos&lane=progress&focus=OWB:034';
const focusedRow2 = t.videoProductionRow(workingCut, NOW, progressBoard);
assert(focusedRow2.includes('is-focus') && focusedRow2.includes('data-film-key="OWB:034"'),
  'Videos row matching Overview focus is marked for scroll/highlight');
context.location.hash = '';
t.resetVideosLanding();

// Schedule: a warning only when readiness can't be verified.
assert.equal(t.readiness(v({youtube: {videoId: 'abcdefghijk', state: 'scheduled'}}), NOW + 864e5, NOW), '');
assert.equal(t.readiness(v({}), NOW + 2 * 864e5, NOW), 'Not uploaded to YouTube yet');
assert.equal(t.readiness(v({youtube: {state: 'scheduled', publishAt: 'x'}}), NOW + 864e5, NOW), '', 'a swap YouTube already has scheduled is not flagged');
assert.equal(t.readiness(v({flags: [{kind: 'approved', text: 'no read-back'}]}), NOW + 864e5, NOW), 'no read-back');
// 10 Nov 2026: a flag written for the Chief is housekeeping, not something Ben is asked. It showed on his Schedule.
{
  const sched = {videoId: 'abcdefghijk', state: 'scheduled', publishAt: '2026-10-29T18:00:00Z', publishAtLondon: 'Thu 29 Oct 18:00'};
  const chief = {kind: 'chief', audience: 'chief', text: 'Chief: brief text still asks Ben for an OK he already gave'};
  assert.equal(t.readiness(v({youtube: sched, flags: [chief]}), NOW + 864e5, NOW), '', 'a Chief-only flag is not a Schedule warning');
  assert.equal(t.readiness(v({youtube: sched, flags: [chief, {kind: 'stuck', text: 'No job queued'}]}), NOW + 864e5, NOW), 'No job queued',
    'a flag for Ben still shows');
  const b = {tracker: {videos: [v({key: 'HOS:007', channel: 'HOS', number: '007', title: 'Why Vaccines Are Named After a Cow', lane: 'approved',
    version: 'v04', youtube: sched, flags: [chief]})]}};
  const page = t.renderTab('schedule', b, NOW);
  assert(page.includes('Why Vaccines Are Named After a Cow') && !page.includes('still asks Ben'), 'the Schedule tab hides the Chief-only flag');
  // The day heading and the time line say when; the row no longer repeats "Scheduled for Thu 29 Oct 18:00 London".
  assert(page.includes('class="meta when">18:00') && !page.includes('Scheduled for Thu 29 Oct 18:00 London'), 'a Schedule row says the time once');
  assert(page.includes('· v04</span>'), 'and keeps channel, kind and version');
  assert(!t.detail(b, 'HOS:007').includes('still asks Ben'), "a video's own page hides the Chief-only flag too");
  console.log('Schedule rows and Chief-only flags OK');
}
assert(t.renderTab('schedule', board, NOW).length > 100);
// One meaning of working: the video flag alone is not an agent working (11 / 1 / 0 no longer disagree).
const flagOnly = t.summary({tracker: {videos: [v({key: 'f', working: true})]}, models: {checkedAt: new Date(NOW).toISOString(), models: []}, owb: {jobs: []}}, NOW);
assert.equal(flagOnly.working.length, 0);
assert.equal(flagOnly.jobs.working, 0);
const ov = t.renderTab('overview', {tracker: {videos: []}, models: {checkedAt: new Date(NOW).toISOString()}, owb: {jobs: [{id: 'J1', status: 'claimed', by: 'gemini', title: 'x'}]}}, NOW);
assert(ov.includes('J1') && ov.includes('active-job-card') && !ov.includes('Agents working now'), 'the compact activity card opens its actual job');
// Every video opens in the hub, never the old board; the detail shows the agent work and its reasons.
for (const tab of ['overview', 'videos', 'review', 'agents', 'schedule']) assert(!t.renderTab(tab, board, NOW).includes('/board'), `${tab} never links to /board`);
const det = t.detail({tracker: {videos: [v({key: 'OWB:005', line: 'Held up by the audit', jobs: [
  {id: 'J1', status: 'blocked', by: 'codex', title: 'audit', hold: {condition: 'after the Chief review'}},
  {id: 'J2', status: 'claimed', by: 'gemini', title: 'build', remaining_action: 'grade', progress: {step: 2, of: 4}}]})]}}, 'OWB:005');
assert(det.indexOf('J2') < det.indexOf('J1'), 'working job first');
assert(det.includes('after the Chief review') && det.includes('2 of 4') && det.includes('Held up by the audit'));
assert(t.detail({tracker: {videos: []}}, 'x').includes('on the board any more'));
// ETA: the pace of reported steps, else the typical time for the kind; overruns say so.
const start = new Date(NOW - 30 * 6e4).toISOString();
t.setBoard({owb: {jobs: [{id: 'J7', claimedAt: start, estMin: 85}]}});
assert.equal(t.etaOf({id: 'J7', progress: {step: 1, of: 4}}, NOW).min, 90, '30 min for 1 of 4 steps -> about 90 min left');
assert.equal(t.etaOf({id: 'J7', progress: {step: 0, of: 4}}, NOW).min, 55, 'no step yet -> typical 85 min less 30 spent');
assert(t.etaText(t.etaOf({id: 'J7', progress: {step: 3, of: 4}}, NOW)).startsWith('about 10 min left (done ~'));
t.setBoard({owb: {jobs: [{id: 'J7', claimedAt: new Date(NOW - 200 * 6e4).toISOString(), estMin: 85}]}});
assert.equal(t.etaText(t.etaOf({id: 'J7'}, NOW)), 'taking longer than usual');
assert.equal(t.etaOf({id: 'J8'}, NOW), null, 'no start time, no ETA');
// MacBook: its own report says why it waits; silence reads as asleep, never as fine.
assert.equal(t.macbookState(null, NOW)[1], 'No report');
assert.deepEqual([...t.macbookState({at: new Date(NOW - 5 * 6e4).toISOString(), state: 'waiting', why: ['on battery']}, NOW)], ['amber', 'Waiting', 'on battery']);
assert.equal(t.macbookState({at: new Date(NOW - 5 * 6e4).toISOString(), state: 'working', job: 'J1122'}, NOW)[2], 'on J1122');
assert(t.macbookState({at: new Date(NOW - 90 * 6e4).toISOString(), state: 'idle'}, NOW)[2].includes('asleep, lid closed or off'));
// Credits: Grok, Claude and Gemini have no meter; the tile says up or out, and when a flagged one is back.
assert.deepEqual([...t.meterless({agent: 'chief', up: false, until: '2026-10-30T07:00:00Z'}, null, NOW)], ['red', 'Out', 'back Fri 07:00']);
assert.deepEqual([...t.meterless({agent: 'claude', up: true}, null, NOW)], ['green', 'Up', 'no meter published']);
assert(t.renderTab('agents', board, NOW).includes('Grok'));
// One job over several videos is one card on Overview, counted once.
const batch = {status: 'claimed', id: 'J1100', by: 'codex', title: 'batch C'};
const ovb = t.renderTab('overview', {tracker: {videos: [v({key: 'a', number: '027', jobs: [batch]}), v({key: 'b', number: '028', jobs: [batch]}),
  v({key: 'c', number: '027', type: 'short', jobs: [batch]})]}, models: {checkedAt: new Date(NOW).toISOString()}, owb: {jobs: [batch]}}, NOW);
assert(ovb.includes('J1100') && !ovb.includes('other active job'), 'a shared job is shown once');
assert.equal(t.jobGroups([v({key: 'a', jobs: [batch]}), v({key: 'b', jobs: [batch]})]).length, 1);
// Videos: a batch job shows its progress once; the other videos say they share it.
const vb = {tracker: {videos: [v({key: 'a', number: '027', jobs: [batch]}), v({key: 'b', number: '028', jobs: [batch]})]}};
const vt = t.renderTab('videos', vb, NOW);
assert.equal((vt.match(/class="doing"/g) || []).length, 0, 'task percentages are kept in Agent work, not video milestone rows');
assert(vt.includes('027') && vt.includes('028') && vt.includes('milestones complete'));
// Videos counts a running studio job too, so it matches Overview's Agents working now.
const vsj = t.renderTab('videos', {tracker: {videos: []}, owb: {jobs: [{id: 'J1199', status: 'claimed', by: 'cursor', title: 'Shorts fix'}]}}, NOW);
assert(vsj.includes('Studio job · not one video') && vsj.includes('data-seg="progress"') && vsj.includes('<b>1</b><span>In progress</span>'), 'Videos shows and counts the studio job under In progress');
// A public video is published, whatever follow-up jobs it has; private ones never ask YouTube for a thumbnail.
const pub = v({key: 'pub', lane: 'progress', youtube: {videoId: 'abcdefghijk', privacy: 'public', state: 'live'}, jobs: [{id: 'J9', status: 'open'}]});
const priv = v({key: 'priv', lane: 'progress', youtube: {videoId: 'bcdefghijkl', privacy: 'private', state: 'scheduled', publishAt: '2026-11-12T18:00:00Z'}});
assert.deepEqual(t.inProgress([pub, priv]).map(x => x.key), [], 'Live and Scheduled are not overview in-progress');
const gg = t.videoGroups([pub, priv]);
assert.deepEqual([gg.scheduled.map(x => x.key), gg.live.map(x => x.key), gg.postlive.map(x => x.key)], [['priv'], [], ['pub']]);
// Post-live = public with open work; Live = public with nothing left; Scheduled needs publishAt (not Post-live).
const sched = v({key: 'sched', lane: 'done', youtube: {videoId: 'cdefghijklm', privacy: 'private', state: 'scheduled', publishAt: '2026-11-12T11:30:00Z'}, jobs: [{id: 'J8', status: 'blocked'}]});
const doneLive = v({key: 'quiet', lane: 'done', youtube: {videoId: 'defghijklmn', privacy: 'public', state: 'live'}, jobs: [{id: 'J7', status: 'done'}]});
const pl = t.videoGroups([sched, doneLive]);
assert.deepEqual([pl.scheduled.map(x => x.key), pl.live.map(x => x.key), pl.postlive.map(x => x.key)], [['sched'], ['quiet'], []]);
assert(t.renderTab('videos', {tracker: {videos: [sched, doneLive]}}, NOW).includes('On YouTube · waiting to go public'));
assert(t.renderTab('videos', {tracker: {videos: [pub]}}, NOW).includes('Public · improvements still open'));
assert(t.thumb(pub).includes('i.ytimg.com') && !t.thumb(priv).includes('i.ytimg.com'));
// Credit bars (J2985): two left-to-right bars (Used vs Time), London reset/renewal times, pace colours, >30h dates, single Cursor & Grok card, and monthly verdicts.
const flow = t.poolMeter('flow', {unit: 'credits', since: '2026-10-12', renews: '2026-11-12', latest: {left: 20870, at: new Date(NOW).toISOString()}},
  {tiers: {flow: [{name: 'Google AI Ultra', gbp: 189.99, allow: 25000, current: true}, {name: 'Google AI £90 tier', gbp: 90, allow: 10000}]}}, NOW);
assert.equal(flow.fig, '17% used');
assert(flow.usedDetail.includes('4,130 of 25,000') && flow.timeDetail.includes('renews Thu 12 Nov'), flow.timeDetail);
assert.equal(flow.tone, 'blue', '17% used with ~54% of the month gone reads well behind time (blue)');
assert(flow.verdict.includes('Could drop to Google AI £90 tier (£90): used 4,130 of its 25,000 allowance'), flow.verdict);
// Past-cycle usage above a cheaper tier blocks suggesting that tier ("Never suggest a tier the history says would have run out").
const flowPast = t.poolMeter('flow', {unit: 'credits', since: '2026-10-12', renews: '2026-11-12', pastCycleMaxUsed: 25030, latest: {left: 20870, at: new Date(NOW).toISOString()}},
  {tiers: {flow: [{name: 'Google AI Ultra', gbp: 189.99, allow: 25000, current: true}, {name: 'Google AI £90 tier', gbp: 90, allow: 10000}]}}, NOW);
assert(flowPast.verdict.startsWith('Keep Google AI Ultra (£189.99):') && flowPast.verdict.includes('last cycle used 25,030'), flowPast.verdict);
// Flow early in cycle (<7 days) waits for a week of data and carries the HOS picture note.
const NOV17 = Date.parse('2026-11-17T12:21:00Z');
const flowEarly = t.poolMeter('flow', {unit: 'credits', since: '2026-11-12', renews: '2026-12-12', pastCycleMaxUsed: 25030, latest: {left: 24500, at: '2026-11-17T11:16:50Z'}},
  {cycles: {flow: {planName: 'Google AI Ultra (30 TB)', gbp: 189.99, start: '2026-11-12', renews: '2026-12-12', next: 'keep Ultra one more month', usageNote: 'History of Science picture work, the main use of Flow, may not have run yet this cycle.'}},
   tiers: {flow: [{name: 'Google AI Ultra', gbp: 189.99, allow: 25000, current: true}, {name: 'Google AI £90 tier', gbp: 90, allow: 10000}]}}, NOV17);
assert.equal(flowEarly.fig, '2% used');
assert(flowEarly.timeDetail.includes('renews Sat 12 Dec') && flowEarly.verdict.includes('Verdict after 1 week of cycle') && flowEarly.extraNote.includes('History of Science picture work'));
const vx = t.poolMeter('vertex', {unit: 'GBP', latest: {left: 69.48, at: new Date(NOW).toISOString()}, series: [['2026-10-02T08:00Z', 100], ['2026-10-20T08:00Z', 80]]}, {}, NOW);
assert.equal(vx.fig, '31% used'); assert(vx.usedDetail.includes('of £100 this month'));
const cx = t.poolMeter('codex', {unit: '%', latest: {left: 40, total: 100, at: new Date(NOW).toISOString(), note: 'weekly 60% used, resets Wed 04 Nov 06:36Z'},
  weeklyHistory: [{firstAt: '2026-10-08T08:00Z', peakUsed: 89, hitLimit: false, inCycle: true}, {firstAt: '2026-10-15T08:00Z', peakUsed: 100, hitLimit: true, inCycle: true}, {firstAt: '2026-10-22T08:00Z', peakUsed: 100, hitLimit: true, inCycle: true}]}, {}, NOW);
assert.equal(cx.fig, '60% used'); assert(cx.timeDetail.includes('resets Wed 4 Nov, 06:36'), cx.timeDetail);
assert(cx.verdict.includes('Keep: hit its weekly limit 2 of 3 weeks'), cx.verdict);
const cl = t.poolMeter('claude', {unit: '%', since: '2026-11-08', renews: '2026-12-08', latest: {left: 38, total: 100, at: '2026-11-17T11:14:43Z', note: 'weekly 62% used, resets Wednesday 10:00 AM; Fable 100% used'},
  weeklyHistory: [{firstAt: '2026-11-17T11:14:43Z', quotaId: 'Claude Ultra (10x)', peakUsed: 62, hitLimit: false, inCycle: true, sublimitHit: 'Fable 100%'}]},
  {tiers: {claude: [{name: 'Claude Ultra (10x)', gbp: 180, allow: 100, current: true}, {name: 'Claude Max (5x)', gbp: 90, allow: 50}]}}, NOV17);
assert(cl.timeDetail.includes('resets Wed 18 Nov, 10:00') && cl.verdict.includes('Keep Claude Ultra (10x) (£180):'), cl.timeDetail + ' / ' + cl.verdict);
// Stale reading (>30h) always shows its date, never a bare percentage, and emits no monthly verdict.
const stalePm = t.poolMeter('cursor', {unit: '%', since: '2026-10-24', renews: '2026-11-24', latest: {left: 20, total: 100, at: new Date(NOV17 - 36 * 36e5).toISOString(), note: 'weekly resets 19 Nov'}}, {}, NOV17);
assert.equal(stalePm.tone, 'amber'); assert(/80% used · \d+ Nov/.test(stalePm.fig), stalePm.fig); assert.equal(stalePm.verdict, '');
assert.equal(t.poolMeter('claude', undefined, {}, NOW), null, 'no reading, no bar');
const ag = t.renderTab('agents', {tracker: {videos: []}, models: {chiefChain: [{agent: 'claude', up: true}]}, credits: {pools: {cursor: {unit: '%', latest: {left: 0, total: 100, at: new Date(NOW).toISOString(), note: 'Weekly included usage 100% used (Grok Bot 54%, Cursor 46%); weekly resets Oct 29'}}}}}, NOW);
assert(ag.includes('<span>Cursor &amp; Grok</span>') && ag.includes('100% used') && ag.includes('Grok Bot 54%, Cursor 46%') && !ag.includes('<span>Grok</span>'), 'Cursor and Grok share one single card');
assert(ag.includes('<strong>Used</strong>') && ag.includes('<strong>Time</strong>'), 'both Used and Time bars render on the card');
assert(ag.includes('class="seg"') && ag.includes('<span>Running</span>') && ag.includes('<span>Queued</span>') && ag.includes('<span>Waiting</span>'), 'Agents shows three matching job-count chips');
assert(ag.includes('class="credits"') && ag.includes('class="credit"'), 'Agents keeps the credits grid');


// Milestones and ETA share the same producer evidence on Overview and video detail.
const tracked = v({production: {asOf: new Date(NOW).toISOString(), milestones: [{id:'edit', label: 'Edit <unsafe>', state: 'done'}, {id:'qa', label: 'Chief QA', state: 'doing'}],
  eta: {state: 'estimated', confidence: 'low', lowerMinutes: 15, upperMinutes: 25, criticalPath: ['qa'], basedOn: 'Git stage transitions'}}});
assert(t.milestoneProgress(tracked, true).includes('11%'));
assert(t.productionDetail(tracked, NOW).includes('~15m–25m'));
assert(t.productionDetail(tracked, NOW).includes('&lt;unsafe&gt;'));
assert(!t.productionDetail(tracked, NOW).includes('<unsafe>'));
assert(t.uatOutlook(v({}), NOW).detail.includes('not been published'));
const blockedProduction = v({production: {milestones: [], eta: {state: 'unavailable', reasons: ['Flow <manual>', 'credit reset']}}});
assert(t.productionDetail(blockedProduction, NOW).includes('Flow &lt;manual&gt;') && t.productionDetail(blockedProduction, NOW).includes('credit reset'));
const trackedBoard={tracker: {videos: [tracked]}};
assert(!t.overview(trackedBoard, NOW).includes('milestones complete'),'Overview home no longer embeds milestone feature copy');
assert(!t.renderTab('review', {tracker: {videos: [tracked, blockedProduction]}}, NOW).includes('15–25 min'));

assert(t.uatOutlook(tracked, NOW + 80 * 6e4).detail.includes('fresh production'));
assert(t.uatOutlook(tracked, NOW + 26 * 6e4).detail.includes('range exceeded'));

// V2: nine unique milestones, independent from task progress and approval waits.
const nine = ['topic','script','sources','vo','shots','picture','edit','thumbs','qa'];
const v2 = v({jobs:[{id:'dup',status:'claimed',progress:{step:99,of:100}}],production:{asOf:new Date(NOW).toISOString(),
  milestones:nine.map((id,i)=>({id,label:id,state:i<3?'done':i===5?'review':'unknown',owner:id==='picture'?'chief':'',
    evidence:id==='picture'?'J1191 complete (parked for Chief picture PASS): all 101/101 Flow v03 rows minted and KEEP…':'',dependsOn:[]})),
  activeStages:['picture'],eta:{state:'unavailable',reasons:['Edit: fewer than 3 comparable historical stages','Chief QA: fewer than 3 comparable historical stages']}}});
assert.equal(t.progressStats(v2).percent,33);
assert.equal(t.progressStats(v2).done,3);
v2.production.milestones.push(v2.production.milestones[0]);
assert.equal(t.progressStats(v2).done,3,'duplicate milestones never inflate counts');
assert.equal(t.currentProduction(v2)[0].id,'picture');
assert.equal(t.stageView(t.currentProduction(v2)[0]).text,'Awaiting approval');
assert(t.productionDetail(v2,NOW).includes('101/101 Flow shots generated'));
assert(t.productionDetail(v2,NOW).includes('View technical details'));
assert(t.productionDetail(v2,NOW).includes('J1191 complete (parked for Chief picture PASS)'));
assert.equal((t.productionDetail(v2,NOW).match(/data-stage="[^"]+"[^>]* open/g)||[]).length,1,'only current stage expanded initially');
assert(t.forecastView(v2,NOW).value==='Pending');
const unassigned = v({production:{milestones:nine.map(id=>({id,state:'unknown'}))}});
assert.equal(t.currentProduction(unassigned).length,0,'unknown is not a current stage');
const approvalDone = v({production:{milestones:[{id:'picture',state:'done',awaitingApproval:true}]}});
assert.equal(t.progressStats(approvalDone).done,0);
const pending1=v({key:'pending1'}),pending2=v({key:'pending2'});
assert.deepEqual(t.sortVideos([pending1,pending2],'uat',NOW).map(x=>x.key),['pending1','pending2']);
assert.equal(t.videoUpdated(v({production:{asOf:new Date(NOW).toISOString()}})),0,'publisher time is not a production update');
assert.equal(t.forecastView(v({...tracked,lane:'done'}),NOW).value,'Handoff complete');
assert(t.detail({tracker:{videos:[v2]}},v2.key).includes('href="#videos"'));
console.log('Studio V2 unit checks OK');

const later = v({key:'later',production:{asOf:new Date(NOW).toISOString(),milestones:[],eta:{state:'estimated',confidence:'low',lowerMinutes:30,upperMinutes:60}}});
const sooner = v({key:'sooner',production:{asOf:new Date(NOW).toISOString(),milestones:[],eta:{state:'estimated',confidence:'low',lowerMinutes:10,upperMinutes:20}}});
assert.deepEqual(t.sortVideos([pending1,later,pending2,sooner],'uat',NOW).map(x=>x.key),['sooner','later','pending1','pending2']);
const updated = v({key:'updated',production:{milestones:[{id:'edit',state:'doing',source:{updatedAt:new Date(NOW).toISOString()}}]}});
assert.deepEqual(t.sortVideos([pending1,updated],'updated',NOW).map(x=>x.key),['updated','pending1']);
assert(t.forecastView(tracked,NOW+80*6e4).value==='Pending');
console.log('Studio app regression and V2 checks OK');

// V3 shared video selectors, calendar weeks, health and deterministic featured selection.
const freshModels={checkedAt:new Date(NOW).toISOString(),models:[]};
const makeBoard=videos=>({tracker:{videos},models:freshModels,owb:{jobs:[]}});
const shared={id:'Jshared',status:'claimed',by:'codex',claimedAt:new Date(NOW).toISOString()};
const producingA=v({key:'OWB:101',jobs:[shared]}), producingB=v({key:'HOS:101',channel:'HOS',jobs:[shared]});
const publicFollowup=v({key:'OWB:102',youtube:{videoId:'abcdefghijk',privacy:'public',state:'live'},jobs:[shared]});
const scheduled=v({key:'OWB:103',lane:'done',youtube:{videoId:'bcdefghijkl',state:'scheduled',publishAt:'2026-10-30T18:00:00Z'}});
const readyFilm=v({key:'OWB:104',lane:'ready',readyFor:'Ben',watch:{url:'https://x/api/watch?v=104'}});
const db=makeBoard([producingA,producingA,producingB,publicFollowup,scheduled,readyFilm,readyFilm]);
const om=t.overviewModel(db,NOW);
assert.equal(om.ready.length,1);assert.equal(om.producing.length,2);assert.equal(om.running.length,1);assert.equal(om.week.length,1);
const nearlyDone=v({key:'blocked',production:{milestones:nine.map((id,i)=>({id,state:i<8?'done':'review'})),activeStages:['qa']}});
const staleBoard={...makeBoard([v({key:'stale',jobs:[{...shared,claimedAt:new Date(NOW-80*6e4).toISOString()}]})]),models:{checkedAt:new Date(NOW-80*6e4).toISOString()}};
assert.equal(t.overviewModel(staleBoard,NOW).status.text,'Attention needed');
assert(!t.overview(staleBoard,NOW).includes('Codex is working'));
assert.equal(t.overviewModel({...db,models:staleBoard.models},NOW).status.text,'Running · Limited','fresh job activity is independent of a stale relay report');
assert.equal(t.overviewModel({...db,models:{...freshModels,models:[{id:'claude',status:'red'}]}},NOW).status.text,'Running · Limited');
assert(t.overview(db,NOW).includes('Codex is working'));
assert.equal(t.overviewModel(makeBoard([]),NOW).status.text,'Waiting');
const weekNow=Date.parse('2026-11-02T12:00:00Z');
const slot=(key,at,state='scheduled')=>v({key,lane:'done',youtube:{state,publishAt:at}});
const weekVideos=[slot('start','2026-11-02T00:00:00Z'),slot('end','2026-11-08T23:59:00Z'),slot('next','2026-11-09T00:00:00Z'),
  slot('live','2026-11-04T18:00:00Z','live'),v({key:'planned',air:'2026-11-05'})];
assert.deepEqual(t.scheduledThisWeek(weekVideos,weekNow).map(r=>r.v.key),['start','end']);
assert.equal(t.weekDates(Date.parse('2026-07-05T23:30:00Z')).start,'2026-07-06','calendar uses London day across BST midnight');
context.location.hash='#videos&view=producing';
assert(t.renderTab('videos',db,NOW).includes('Producing · 2 unique videos'));
context.location.hash='#schedule&view=week';
{
  const sch = t.renderTab('schedule',db,NOW);
  assert(sch.includes('This week · scheduled <span class="n">1</span>'));
  assert(sch.includes('class="seg"') && sch.includes('aria-label="Schedule counts"'), 'Schedule uses shared matching chip row');
  assert(sch.includes('<span>This week</span>') && sch.includes('<span>Next week</span>') && sch.includes('<span>Scheduled</span>'), 'Schedule shows three matching week chips');
  // Chips are summary-only (divs), not lane filters — both week lists stay visible even on view=week.
  assert(!/aria-label="Schedule counts"[\s\S]*?<button/.test(sch), 'Schedule chips are not filter buttons');
  assert(sch.includes('Next week <span class="n">') || sch.includes('>Next week<'), 'Next week list stays visible under the chips');
  assert(/Schedule counts[\s\S]*This week · scheduled[\s\S]*Next week/.test(sch), 'This week then Next week stay stacked under the chips');
}
context.location.hash='';
assert.equal((t.overview(db,NOW).match(/class="featured-video"/g)||[]).length,0,'Overview home no longer carries the feature card');
assert(!t.overview(db,NOW).includes('How this estimate works'));
assert(!t.overview(db,NOW).includes('overview-feature')&&!t.overview(db,NOW).includes('Next in production')&&!t.overview(db,NOW).includes('Ready for your review'));
console.log('Studio V3 selector and Overview checks OK');

const identicalSlot=[slot('OWB:s1','2026-11-04T18:00:00Z'),slot('OWB:s2','2026-11-04T18:00:00Z')];
identicalSlot[0].youtube.videoId='abcdefghijk';identicalSlot[1].youtube.videoId='bcdefghijkl';
assert.equal(t.scheduledThisWeek(identicalSlot,weekNow).length,2,'distinct videos sharing a slot are still two scheduled videos');
const ytReady=v({key:'physical',youtube:{videoId:'abcdefghijk',state:'private'}});
assert.equal(t.uniqueVideos([ytReady,{...ytReady,key:'alias'},ytReady]).length,1);
assert.equal(t.uniqueVideos([v({key:'same'}),v({key:'same',youtube:{videoId:'abcdefghijk'}})]).length,1);
assert.equal(t.producingVideos([v({key:'backlog',lane:'upcoming',production:nearlyDone.production})]).length,0,'backlog milestones do not silently promote a video into active production');

const runningTask={id:'Jactual',status:'claimed',by:'codex',title:'Assemble the film',remaining_action:'Finish the recorded edit',claimedAt:new Date(NOW-10*6e4).toISOString(),progress:{step:2,of:5}};
const activityBoard={tracker:{videos:[]},models:freshModels,owb:{jobs:[runningTask,{id:'q',status:'open'},{id:'h',status:'blocked'}]}};
const activeHtml=t.activityCard(activityBoard,NOW);
assert(activeHtml.includes('Active jobs')&&activeHtml.includes('Running now'));
assert(activeHtml.includes('Codex is working')&&activeHtml.includes('Jactual'));
assert(activeHtml.includes('2 / 5 steps (40%)')&&activeHtml.includes('~15m ETA'));
assert(activeHtml.includes('#agents&job=Jactual')&&activeHtml.includes('aj-bar'));
assert.equal((activeHtml.match(/aj-bar/g)||[]).length,1,'one claimed job still shows one progress bar');
assert.equal((activeHtml.match(/is working/g)||[]).length,1);
// Two agents running → two cards / two bars (Ben, 6 Nov evening) — not "+N other active job".
const geminiTask={id:'Jgemini',status:'claimed',by:'gemini',title:'Check the sources',remaining_action:'Verify every MUST QUOTE row',
  claimedAt:new Date(NOW-8*6e4).toISOString(),progress:{step:1,of:3}};
const twoAgentsHtml=t.activityCard({...activityBoard,owb:{jobs:[runningTask,geminiTask,{id:'q',status:'open'},{id:'h',status:'blocked'}]}},NOW);
assert(twoAgentsHtml.includes('Codex is working')&&twoAgentsHtml.includes('Gemini is working'));
assert(twoAgentsHtml.includes('Jactual')&&twoAgentsHtml.includes('Jgemini'));
assert(twoAgentsHtml.includes('Active jobs (2)')&&twoAgentsHtml.includes('Running now'));
assert.equal((twoAgentsHtml.match(/aj-bar/g)||[]).length,2,'each running agent gets its own progress bar');
assert.equal((twoAgentsHtml.match(/is working/g)||[]).length,2);
assert(!twoAgentsHtml.includes('activity-footer')&&!twoAgentsHtml.includes('queued ·'),'compact Active jobs drops the queued/waiting footer');
assert(!twoAgentsHtml.includes('other active job'),'no collapsed "+N other" summary when multiple agents run');
const sameAgentTwo=t.activityCard({...activityBoard,owb:{jobs:[runningTask,{...runningTask,id:'Jsecond',remaining_action:'Second cut'}]}},NOW);
assert.equal((sameAgentTwo.match(/aj-bar/g)||[]).length,2);
assert(!sameAgentTwo.includes('+1 other active job'));
const missingHtml=t.activityCard({...activityBoard,owb:{jobs:[{...runningTask,progress:null,claimedAt:''}]}},NOW);
assert(!missingHtml.includes('aj-bar')&&missingHtml.includes('Progress n/a'));
const idleHtml=t.activityCard(makeBoard([]),NOW);
assert(idleHtml.includes('Studio waiting for next job')&&idleHtml.includes('Active jobs')&&!idleHtml.includes('Running now'));
for(const progress of [{step:-1,of:5},{step:6,of:5},{step:2,of:0},{step:1.5,of:5}, {step:'<img>',of:5}]) assert.equal(t.recordedTaskProgress({progress}),null);
assert(!t.activityCard({...activityBoard,owb:{jobs:[{...runningTask,progress:{step:5,of:5},estMin:100}]}},NOW).includes('~15m ETA'));
console.log('Studio active-job card checks OK');

// Published status overrides stale production lanes and follow-up jobs, without fabricating 100% history.
const publicMissing=v({key:'published',lane:'progress',youtube:{state:'live',privacy:'public',videoId:'abcdefghijk'},jobs:[{id:'followup',status:'claimed',progress:{step:1,of:2}}]});
assert.equal(t.stage(publicMissing),'Published');
const publishedRow=t.videoProductionRow(publicMissing,NOW);
assert(!publishedRow.includes('0%')&&!publishedRow.includes('UAT:')&&!publishedRow.includes('In progress'));
assert(!publishedRow.includes('50%'),'follow-up task progress is not published-video progress');
assert(publishedRow.includes('Published'));
const publishedDetail=t.productionDetail(publicMissing,NOW);
assert(publishedDetail.includes('Published on YouTube')&&publishedDetail.includes('Recorded production history'));
assert(!publishedDetail.includes('role="progressbar"')&&!publishedDetail.includes('progress-number'));
assert(publishedDetail.includes('Unconfirmed'),'unknown history stays unknown, not changed to complete');
assert(t.videoGroups([publicMissing]).postlive.some(x=>x.key==='published'));  // live with a follow-up job: Post-live lane
assert.equal(t.videoGroups([publicMissing]).progress.length,0);
assert.equal(t.videoGroups([publicMissing]).uat.length,0);
assert(t.videoProductionRow(v({key:'unfinished'}),NOW).includes('0%'),'active production still uses recorded milestone counts');
console.log('Published-video regression checks OK');

// Blocker guidance uses actual holds and explicit stage references, never a guessed owner or release time.
const blockedEdit={id:'edit',label:'Edit',state:'blocked',source:{ref:'d0b04b5e0'},evidence:'d0b04b5e0',jobs:[]};
const inputJob={id:'J1471',stage:'',status:'blocked',by:'codex',title:'Correct openings',remaining_action:'Identify approved moving ISS input, then correct and review the openings',after:'J1468',hold:{type:'input',condition:'Approved ISS interval for AR2 0-2.4s plus loop preroll remains missing. Correct masters and run the affected checks.',checked_at:new Date(NOW-10*6e4).toISOString(),check_at:new Date(NOW+30*6e4).toISOString()},result:'Inspection d0b04b5e0; no suitable approved input.'};
const blockedFilm=v({key:'OWB:030',jobs:[{id:'other',status:'blocked',by:'cursor',hold:{condition:'Unrelated video gate'}},inputJob],production:{milestones:[blockedEdit],activeStages:['edit'],eta:{state:'unavailable'}}});
const compactStage=t.currentStageCard(blockedFilm);
assert(compactStage.includes('data-open-stage="edit"')&&compactStage.includes('More information'));
assert(!compactStage.includes('blocker-guide')&&!compactStage.includes('Full recorded blocker'));
const guidance=t.blockerModel(blockedFilm,blockedEdit);
assert.equal(guidance.job.id,'J1471');assert.equal(guidance.scope,'reference');assert.equal(guidance.owner,'Codex');
assert(guidance.why.includes('International Space Station'));assert(guidance.action.includes('Identify approved'));
t.setBoard({owb:{jobStates:{J1468:{status:'done'}}}});
const guideHtml=t.blockerGuide(blockedFilm,blockedEdit,NOW);
assert(guideHtml.includes('What it is waiting for')&&guideHtml.includes('What moves it on')&&guideHtml.includes('#agents&job=J1471'));
assert(guideHtml.includes('J1468 · Completed')&&guideHtml.includes('Next recorded check'));
assert(guideHtml.includes('not a promise')&&guideHtml.includes('1 other recorded video hold'));
assert(guideHtml.includes(inputJob.hold.condition),'original condition is available unmodified');
assert(!guideHtml.includes('Resolve the recorded blocker'));
const missingGuide=t.blockerModel(v({jobs:[]}),blockedEdit);
assert(missingGuide.why.includes('no stage-specific reason'));assert.equal(missingGuide.owner,'Not recorded');assert(missingGuide.action.includes('No unblock action'));
const videoOnly=t.blockerModel(v({jobs:[{...inputJob,result:'No reference',hold:{condition:'Waiting for footage'}}]}),blockedEdit);
assert.equal(videoOnly.scope,'video');
const reviewStageFixture={id:'picture',label:'Picture',state:'review',reviewer:'claude',jobs:[]};
const reviewGuide=t.blockerModel(blockedFilm,reviewStageFixture);
assert.equal(reviewGuide.scope,'stage');assert(reviewGuide.why.includes('Claude'));assert(!reviewGuide.why.includes('ISS'));
const overdue=t.blockerGuide(v({jobs:[{...inputJob,stage:'edit',hold:{condition:'Waiting for <unsafe>',check_at:new Date(NOW-6e4).toISOString()}}]}),blockedEdit,NOW);
assert(overdue.includes('Check overdue')&&overdue.includes('&lt;unsafe&gt;')&&!overdue.includes('<unsafe>'));
assert(!t.blockerReason('Approved ISS input found; waiting for edit review.').includes('is missing'));
console.log('Studio blocker guidance checks OK');

const ownStageJob={...inputJob,id:'Jstage',stage:'edit',by:'gemini',hold:{condition:'Awaiting the recorded edit review'}};
assert.equal(t.blockerModel(v({jobs:[inputJob,ownStageJob]}),blockedEdit).job.id,'Jstage','explicit stage mapping outranks a reference match');
assert(!t.blockerModel(v({jobs:[{...inputJob,status:'done'}]}),blockedEdit).job,'completed records cannot become active blockers');

// Raw open is not ready: workflow dependencies/date gates control the activity footer.
const dispatchBoard={models:{checkedAt:new Date(NOW).toISOString()},tracker:{videos:[]},owb:{jobs:[{id:'future',status:'open'},{id:'dependent',status:'open'},{id:'ready',status:'open'}]},workflow:{at:new Date(NOW).toISOString(),states:{future:{state:'waiting'},dependent:{state:'waiting'},ready:{state:'queued'}}}};
assert.equal(t.overviewModel(dispatchBoard,NOW).queued.length,1);
assert.equal(t.overviewModel(dispatchBoard,NOW).held.length,2);
assert(t.activityCard(dispatchBoard,NOW).includes('Ready work waiting for dispatch'));
dispatchBoard.workflow.states.ready.state='waiting';
assert(t.activityCard(dispatchBoard,NOW).includes('No job running · work is waiting'));
assert(!t.activityCard(dispatchBoard,NOW).includes('0 queued · 3 waiting'),'queued/waiting footer is gone from Active jobs');
console.log('Dispatch visibility checks OK');

dispatchBoard.owb.jobs.push({id:'chiefReview',status:'blocked',by:'cursor',title:'Review the output'});
dispatchBoard.workflow.states.chiefReview={state:'running'};
dispatchBoard.workflow.active=[{id:'chiefReview',worker:'codex',progress:{step:1,of:3}}];
assert(t.activityCard(dispatchBoard,NOW).includes('Codex is working'));
assert(t.activityCard(dispatchBoard,NOW).includes('1 / 3 steps'));
assert.equal(t.overviewModel(dispatchBoard,NOW).running.length,1);
// Missing milestone data must explain the gap without inventing approval or linking unrelated jobs.
const unknownQA={id:'qa',label:'Chief QA',state:'unknown',dependsOn:['edit','thumbs']};
const completedPrereqs=[{id:'edit',label:'Edit',state:'done'},{id:'thumbs',label:'Packaging',state:'done'},unknownQA];
const qaVideo=v({production:{milestones:completedPrereqs},jobs:[{id:'unrelated',stage:'',status:'blocked',remaining_action:'Repair a Short'}]});
let qaContext=t.stageExplanation(qaVideo,unknownQA);
assert(qaContext.why.includes('no recorded review decision'));assert(!qaContext.job);
assert(qaContext.action.includes('queue its review'));assert(qaContext.owner.includes('Chief owns QA'));
const qaHtml=t.milestoneCard(qaVideo,unknownQA,'qa');
assert(qaHtml.includes('QA decision not recorded')&&!qaHtml.includes('Unassigned')&&!qaHtml.includes('Open stage details for'));
const scheduledQA=t.stageExplanation({...qaVideo,youtube:{state:'scheduled',publishAtLondon:'Sun 22 Nov 2026 18:00 GMT'}},unknownQA);
assert(scheduledQA.why.includes('already scheduled')&&scheduledQA.why.includes('22 Nov'));
assert(scheduledQA.action.includes('not a reason to restart production'));
const waitingQA=t.stageExplanation({...qaVideo,production:{milestones:[{id:'edit',label:'Edit',state:'blocked'},unknownQA]}},unknownQA);
assert(waitingQA.why.includes('Edit (Waiting)'));
const linkedQA=t.stageExplanation({...qaVideo,jobs:[{id:'Jreview',stage:'qa',status:'claimed',by:'codex',remaining_action:'Review the final cut'}]},unknownQA);
assert.equal(linkedQA.job.id,'Jreview');assert.equal(linkedQA.owner,'Codex');assert(linkedQA.why.includes('claimed'));
assert(t.stageExplanationHtml({...qaVideo,jobs:[{id:'Jreview',stage:'qa',status:'open',title:'<unsafe>'}]},unknownQA).includes('&lt;unsafe&gt;'));
console.log('Stage explanation checks OK');
// Overview home no longer shows Ready for review / Next in production (Review tab owns that).
const notReadyOverview=t.overview({tracker:{videos:[v({key:'blocked-example',lane:'progress'})]},owb:{jobs:[]}},NOW);
assert(!notReadyOverview.includes('Next in production')&&!notReadyOverview.includes('Ready for your review')&&!notReadyOverview.includes('overview-feature'));
assert(!notReadyOverview.includes('Next for your review')&&!notReadyOverview.includes('▶ Watch & review'));
const readyBoard={tracker:{videos:[v({key:'watch-now',lane:'ready',readyFor:'Ben',watch:{url:'https://example.com/cut.mp4',version:'v02'}})]},owb:{jobs:[]}};
const readyOverview=t.overview(readyBoard,NOW);
assert(!readyOverview.includes('Ready for your review')&&!readyOverview.includes('▶ Watch & review v02')&&!readyOverview.includes('overview-feature'));
assert.equal(t.overviewModel(readyBoard,NOW).ready.length,1,'ready cuts still count in To review');
const readyReview=t.renderTab('review',readyBoard,NOW);
assert(readyReview.includes('href="#uat=watch-now"')&&(readyReview.includes('▶ Watch & review v02')||readyReview.includes('Watch &amp; review v02')),
  'Watch CTA lives on the Review tab');
const missingDelivery=t.overview({tracker:{videos:[v({key:'missing-watch',lane:'ready',readyFor:'Ben'})]},owb:{jobs:[]}},NOW);
assert(!missingDelivery.includes('▶ Watch & review')&&!missingDelivery.includes('overview-feature'));
console.log('Review readiness wording and Watch CTA checks OK');
// Activity video context comes from existing associations, never guessed from a job title.
const contextVideos=[v({key:'HOS:008',channel:'HOS',title:'How Franklin Tamed Lightning',jobs:[{id:'J1757'}]}),v({key:'OWB:030',channel:'OWB',title:'Apophis'})];
const contextBoard={tracker:{videos:contextVideos},owb:{jobs:[{id:'parent',repo:'hos',film:'008'}]}};
assert(t.activityVideoContext(contextBoard,{id:'J1757'}).label.includes('Franklin'));
assert(t.activityVideoContext(contextBoard,{id:'x',taskKeys:['HOS:008','HOS:008']}).count===1);
assert(t.activityVideoContext(contextBoard,{id:'x',repo:'hos',film:'008'}).label.includes('History of Science'));
assert(t.activityVideoContext(contextBoard,{id:'x',recheck_of:'parent'}).label.includes('Franklin'));
assert.equal(t.activityVideoContext(contextBoard,{id:'x',taskKeys:['HOS:008','OWB:030']}).count,2);
assert(t.activityVideoContext(contextBoard,{id:'x',taskKeys:['HOS:999']}).label.includes('title not recorded'));
assert(t.activityVideoContext(contextBoard,{id:'x',title:'HOS 008 mentioned in prose'}).label.includes('no video linked'));
console.log('Activity video context checks OK');

const escapedContext=t.activityCard({...activityBoard,tracker:{videos:[v({key:'HOS:008',channel:'HOS',title:'<svg onload=alert(1)>',jobs:[{id:'Jactual'}]})]}},NOW);
assert(!escapedContext.includes('<svg onload'), 'compact Active jobs does not dump a raw video title XSS payload');
assert(t.activityVideoContext({tracker:{videos:[v({key:'HOS:008',channel:'HOS',title:'<svg onload=alert(1)>',jobs:[{id:'Jactual'}]})]}},{id:'Jactual'}).label.includes('<svg onload'),
  'activityVideoContext still exposes the raw title for callers that escape it');

// A follow-up checkpoint is distinct from the ready review's start and from real device capacity.
const reviewParent={id:'J1834',status:'blocked',by:'codex',hold:{condition:'Parked for Chief approval of delivered candidate',check_at:new Date(NOW+60*6e4).toISOString()}};
const reviewTask={id:'J1841',recheck_of:'J1834',status:'open'};
const busyTask={id:'J1835',status:'claimed',by:'codex',title:'Check another film'};
const reviewBoard={owb:{jobs:[reviewParent,reviewTask,busyTask]},models:{checkedAt:new Date(NOW).toISOString(),chief:{agent:'codex'}},workflow:{at:new Date(NOW).toISOString(),states:{J1841:{state:'queued'}}}};
let reviewInfo=t.reviewQueueInfo(reviewBoard,reviewParent,NOW,{at:new Date(NOW).toISOString(),state:'waiting',why:['in use']});
assert(reviewInfo.ready&&reviewInfo.busy.id==='J1835');assert(reviewInfo.macbookText.includes('in use'));assert(reviewInfo.availability.includes('No reliable'));
assert(!t.reviewQueueInfo(reviewBoard,{...reviewParent,hold:{condition:'Missing footage'}},NOW));
reviewInfo=t.reviewQueueInfo({...reviewBoard,models:{...reviewBoard.models,checkedAt:new Date(NOW-10*6e4).toISOString()}},reviewParent,NOW);
assert(!reviewInfo.busy&&reviewInfo.macbookText.includes('stale or missing'));
t.setBoard(reviewBoard);
const reviewHtml=t.blockerGuide(v({jobs:[reviewParent]}),{id:'edit',label:'Edit',state:'review',jobs:[reviewParent]},NOW);
assert(reviewHtml.includes('Awaiting Chief review')&&reviewHtml.includes('review queued and eligible now')&&reviewHtml.includes('#agents&job=J1841'));
assert(reviewHtml.includes('Previous worker')&&reviewHtml.includes('does not schedule or delay'));
console.log('Review queue and capacity explanation checks OK');

reviewBoard.owb.jobs.push({id:'J1844',kind:'review',ref:'J1834',status:'open',for:'gemini'});
reviewBoard.workflow.states.J1844={state:'queued'};
const specialistInfo=t.reviewQueueInfo(reviewBoard,reviewParent,NOW);
assert.equal(specialistInfo.reviewer,'Gemini');assert.equal(specialistInfo.task.id,'J1844');assert(!specialistInfo.busy,'Codex work does not establish Gemini is busy');

assert.equal(t.stageView({id:'edit',state:'blocked',jobs:[reviewParent]}).text,'Awaiting review');

reviewBoard.workflow.states.J1835={state:'running'};
assert.equal(t.reviewQueueInfo(reviewBoard,reviewParent,NOW).miniBusy.id,'J1835');

assert(t.activityVideoContext(contextBoard,{id:'specialist',kind:'review',ref:'parent'}).label.includes('no video linked'));
contextBoard.owb.jobs.push({id:'J1834',repo:'hos',film:'008'});
assert(t.activityVideoContext(contextBoard,{id:'J1844',kind:'review',ref:'J1834'}).label.includes('Franklin'));

// Live execution lease reports startup without fabricating a claim, progress or task ETA.
const startupBoard={models:{checkedAt:new Date(NOW).toISOString(),models:[]},tracker:{videos:[]},owb:{jobs:[{id:'Jlaunch',status:'open',title:'Prepare the selected review',progress:{step:3,of:3}}]},workflow:{at:new Date(NOW).toISOString(),states:{Jlaunch:{state:'starting'}},active:[{id:'Jlaunch',worker:'gemini',mode:'starting',phase:'starting',startedAt:new Date(NOW-6e4).toISOString(),expiresAt:new Date(NOW+10*6e4).toISOString()}]}};
const startupHtml=t.activityCard(startupBoard,NOW), startupModel=t.overviewModel(startupBoard,NOW);
assert(startupHtml.includes('Gemini is starting')&&startupHtml.includes('Claim pending')&&startupHtml.includes('Starting…'));
assert(!startupHtml.includes('aj-bar')&&!startupHtml.includes('~15m ETA'));
assert.equal(startupModel.queued.length,0);assert.equal(startupModel.running.length,1);assert.equal(startupModel.status.text,'Starting');
const expiredStartup=t.overviewModel(startupBoard,NOW+11*6e4);assert.equal(expiredStartup.running.length,0);assert.equal(expiredStartup.status.text,'Attention needed');
const onlyHeartbeat={...startupBoard,workflow:{},owb:{jobs:[{id:'Jlaunch',status:'open'}]},models:{checkedAt:new Date(NOW).toISOString(),runner:{state:'working',job:'Jlaunch'}}};
assert.equal(t.overviewModel(onlyHeartbeat,NOW).running.length,0,'heartbeat alone never fabricates active work');
console.log('Starting-worker visibility checks OK');

// Delivered cuts retain missing historical stages without misleading completion percentages.
const readyHistory=v({key:'HOS:008',channel:'HOS',version:'v03',lane:'ready',readyFor:'Ben',watch:{url:'https://example.test/v03'},production:{milestones:[{id:'topic',state:'done'},{id:'script',state:'done'},{id:'vo',state:'done'},{id:'picture',state:'doing'}]}});
const readyHistoryHtml=t.productionDetail(readyHistory,NOW);
assert(readyHistoryHtml.includes('Ready for your review')&&readyHistoryHtml.includes('Recorded production history'));
assert(!readyHistoryHtml.includes('progress-number')&&!readyHistoryHtml.includes('role="progressbar"')&&!readyHistoryHtml.includes('Current stage'));
assert.equal(t.progressStats(readyHistory).done,3,'history is never silently promoted to 100%');
assert(!t.overview({tracker:{videos:[readyHistory]}},NOW).includes('33%'),'ready feature does not report historical coverage as production progress');
const reviewChanged={...readyHistory,check:{verdict:'change',version:'v03',handled:false}};
assert.equal(t.forBen([reviewChanged]).length,0,'unhandled same-version changes override a stale ready lane');
assert.equal(t.stage(reviewChanged),'Fixing your changes');
assert(t.productionDetail(reviewChanged,NOW).includes('Changes requested'));
assert(!t.forecastView(reviewChanged,NOW).reason.includes('Your review can start'));
assert.equal(t.forBen([{...reviewChanged,version:'v04'}]).length,1,'old-version feedback does not block a new cut');
assert.equal(t.forBen([{...reviewChanged,check:{...reviewChanged.check,handled:true}}]).length,1,'handled feedback does not suppress a fresh recorded handoff');
const postPublish=t.productionDetail({...publicMissing,jobs:[...publicMissing.jobs,...publicMissing.jobs]},NOW);
assert(postPublish.includes('Post-publication work')&&postPublish.includes('1 job'));
assert(postPublish.includes('#agents&job=followup'),'follow-up work is linked to its actual job');
assert(!postPublish.includes('progress-number'));
console.log('Delivered-cut historical coverage and post-publication work checks OK');

assert.equal(t.producingVideos([reviewChanged]).length,1,'stale ready lane plus current changes remains in producing count');
assert(!t.videoProductionRow(readyHistory,NOW).includes('33%'));
assert(!t.videoProductionRow(reviewChanged,NOW).includes('33%'));
assert.equal(t.forecastView({...publicMissing,version:'v03',check:{verdict:'change',version:'v03',handled:false}},NOW).value,'Handoff complete','publication overrides old review feedback');

assert(!t.detail({tracker:{videos:[{...publicMissing,jobs:[...publicMissing.jobs,...publicMissing.jobs]}]}},publicMissing.key).includes('2 jobs'),'technical linked-job count is also deduplicated');

const scheduledHistory=v({youtube:{state:'scheduled',privacy:'private'},production:readyHistory.production});
assert(!t.milestoneProgress(scheduledHistory).includes('UAT handoff complete'),'a schedule does not establish Ben approval');
assert(t.productionDetail(scheduledHistory,NOW).includes('Scheduled on YouTube'));
assert(!t.productionDetail(scheduledHistory,NOW).includes('progress-number'));

// Cut identity and aggregate history must stay separate, including cached board payloads.
const mixedCut=v({key:'OWB:030',version:'v13a',watch:{url:'https://example.test/watch',file:'OWB UAT/030_apophis_short_v13a_PHONE.mp4'},production:{milestones:['topic','script','sources','vo','shots','picture','edit','thumbs','qa'].map(id=>({id,state:id==='edit'?'blocked':id==='qa'?'unknown':'done',source:id==='edit'?{note:'AR cohort: separate replacement work'}:{}}))}});

// Stage row counts explain real sub-stage work without becoming video/time progress.
const hosRows=nine.map(id=>({id,label:id,state:['topic','script','sources','vo'].includes(id)?'done':id==='picture'?'doing':'unknown',
  summary:id==='picture'?'70/90 picture rows recorded':'',evidence:id==='picture'?'/private/internal-generation-log':''}));
const hosPicture=v({key:'HOS:009',channel:'HOS',production:{milestones:hosRows,activeStages:['picture'],eta:{state:'unavailable'}}});
const hosBoard={tracker:{videos:[hosPicture]}};
assert(!t.overview(hosBoard,NOW).includes('70/90 picture rows recorded'),'Overview home no longer embeds the feature card');
const normalized=t.normalizeCut(mixedCut);
assert.equal(normalized.type,'short');assert.equal(normalized.key,'OWB:030');assert.equal(mixedCut.type,'long','source records are unchanged');
const mixedBoard={tracker:{videos:[mixedCut]}};
assert(!t.overview(mixedBoard,NOW).includes('Cut progress'),'Overview home no longer embeds cut progress feature copy');
assert(!t.videoProductionRow(mixedCut,NOW).includes('78%'));
const mixedDetail=t.productionDetail(mixedCut,NOW);
assert(mixedDetail.includes('Progress for this cut unconfirmed')&&mixedDetail.includes('Related project history · 7 of 9'));
assert(!mixedDetail.includes('progress-number')&&!mixedDetail.includes('role="progressbar"'));
assert(!t.forecastView(mixedCut,NOW).credible);
assert.equal(t.progressStats(mixedCut).done,7,'original history is retained');
assert(t.productionDetail({...mixedCut,lane:'ready',readyFor:'Ben'},NOW).includes('Ready for your review'));
assert.equal(t.normalizeCut({...mixedCut,youtube:{videoId:'publishedLong',state:'live'}}).type,'long');
console.log('Exact-cut identity and mixed-scope progress checks OK');

const exactCut={...normalized,production:{...mixedCut.production,scope:'cut',scopeVersion:'v13a'}};
assert(!t.unconfirmedCut(exactCut));assert(t.milestoneProgress(exactCut).includes('78%'));
assert(t.unconfirmedCut({...exactCut,version:'v14'}),'a later cut cannot borrow an earlier version mapping');

assert(t.unconfirmedCut({...exactCut,watch:{...exactCut.watch,version:'v12'}}),'watch and card versions must agree');

// Queue forecast (Ben, 5 Nov 2026): each queued job says who it waits for, its place in line and when it starts.
// Overview tidy (Ben, 6 Nov 2026): hide idle empty agent rows, drop min/job, plain unavailable, wrap clear times.
{
  const qb = {queueForecast: {jobs: {J7: {agent: 'gemini', pos: 4, startAt: '2026-11-05T11:40:00Z'}},
    noAgent: {J8: 'waiting for codex: marked down'},
    agents: [{agent: 'gemini', up: true, now: 'J6', freeAt: '2026-11-05T10:40:00Z', queued: 4, clearAt: '2026-11-05T13:00:00Z', minutesPerJob: 48},
             {agent: 'cursor', up: false, why: 'out of credit until 2026-11-06'},
             {agent: 'macbook', up: true, now: '', queued: 0, freeAt: '2026-11-05T10:00:00Z', clearAt: '2026-11-05T10:00:00Z', minutesPerJob: 150},
             {agent: 'claude', up: false, why: 'no Claude run for 647 min (heartbeat stale)'}], note: 'Estimate'}};
  const line = t.forecastLine(qb, {id: 'J7'});
  assert(line.startsWith('Next for Gemini · #4 in line · starts about'), line);
  assert.equal(t.forecastLine(qb, {id: 'J8'}), 'Waiting for codex: marked down');
  assert.equal(t.forecastLine(qb, {id: 'J9'}), '');
}
{
  const now = Date.parse('2026-11-06T10:51:00Z');
  const qb = {machines: {machines: [
    {id: 'mini', name: 'Mac mini', done24: 45, now: [{id: 'J2276', title: 'Verify condition for J2033', agent: 'gemini'}],
      byAgent: {gemini: 28, cursor: 10, codex: 7}, seen: '2026-11-06T10:50:00Z'},
    {id: 'macbook', name: 'MacBook Pro', done24: 12, now: [], why: 'no MacBook job waiting',
      byAgent: {macbook: 7, 'macbook-2': 5}, agents: ['codex', 'gemini', 'claude', 'cursor'], seen: '2026-11-06T10:47:00Z'},
    {id: 'cloud', name: 'Claude (cloud)', done24: 5, now: [], byAgent: {claude: 5}, seen: '2026-11-05T22:51:00Z'},
  ]}, queueForecast: {agents: [
    {agent: 'gemini', up: true, now: 'J2276', freeAt: '2026-11-06T11:30:00Z', queued: 2, clearAt: '2026-11-06T14:00:00Z'},
    {agent: 'macbook', up: true, now: '', queued: 0},
  ], note: 'Estimate'}};
  const card = t.machinesCard(qb, now);
  assert(card.includes('Mini') && card.includes('45') && card.includes('mc-row'), card);
  assert(card.includes('mc-chip') && card.includes('light-green'), 'working machine gets a green traffic light');
  assert(card.includes('MacBook') && card.includes('Claude') && card.includes('Grok'), 'four machine chips stay in one row');
  assert(!card.includes('Verify condition for J2033'), 'long machine job titles are not dumped on Overview chips');
  assert(!card.includes('By gemini') && !card.includes('By macbook') && !/By claude/.test(card), 'per-machine By splits are gone');
  assert(!card.includes('Agents here'), 'Agents here CLI list is gone');
  assert(!card.includes('overview-agents'), 'Machines section does not swallow Agents');
  assert((card.match(/aria-label="Machines"/g)||[]).length===1, 'Machines is its own section');
  const ov = t.overview({tracker:{videos:[]}, ...qb}, now);
  assert(ov.includes('class="seg"') && ov.includes('To review') && ov.includes('Producing') && ov.includes('This week'), 'Overview uses matching KPI chips');
  assert(ov.includes('4 total') && ov.includes('1 on · 45 done'), 'Machines header shows total and chip captions');
  // 8 Nov 2026: an open studio job after a finished one, titled "... stage for Ben UAT watch", is not Needs attention.
  const ovStage = t.overview({tracker: {videos: []}, machines: {machines: []}, progress24h: {hours: 24, films: [
    {film: 'OWB:033', title: 'Uranus', jobs: 1, items: [{id: 'J2404', title: '033 Uranus: review long master v01 (J2403) + stage for Ben UAT watch',
      status: 'open', stage: 'edit', after: 'J2403', progress: {step: 2, of: 4}}]}], focus: ['OWB:033'],
    glance: {doneToday: 0, left: 1, blocked: 0, blockedJobs: []}}}, Date.parse('2026-11-08T22:41:00Z'));
  assert(!ovStage.includes('Needs attention'), 'an open job that will stage a watch for Ben is not a can\'t-run job');
  assert(ov.indexOf('overview-machines') < ov.indexOf('overview-activity'), 'Machines sit above Active jobs');
  assert(ov.includes('Active jobs'), 'Active jobs section uses the cleaner label');
  assert(!ov.includes('overview-agents') && !ov.includes('Agents</h2>'), 'Overview home does not repeat the Agents tab');
  assert(!ov.includes('overview-next-live') && !ov.includes('Next to go live'), 'Overview home does not list Next to go live');
  assert(!ov.includes('overview-feature') && !ov.includes('Next in production') && !ov.includes('Ready for your review'),
    'Overview home drops Ready for review / Next in production');
}
console.log('Queue forecast checks OK');

// Last 24 hours: quiet film cards with remaining-to-go-live checklist behind a disclosure (Ben, 6 Nov 2026).
{
  const p24 = {
    hours: 24, jobsDone: 57, videoJobs: 30, otherJobs: 27, milestones: 3,
    byAgent: {gemini: 22, codex: 10},
    glance: {
      doneToday: 9, left: 4, blocked: 1,
      blockedJobs: [{id: 'J2142', film: 'OWB:032', title: '032 pebble ruler review', status: 'blocked',
        waitKind: 'after', why: 'Will run automatically after J2141 (032 picture harvest)'}],
      nextLive: [
        {key: 'OWB:025', title: 'Could a Robot Survive on Mars?', at: '2026-11-08T18:00:00.000Z', atLondon: 'Sun 8 Nov 2026 18:00 GMT', type: 'long'},
        {key: 'OWB:025:S:iyvWYFP_ETA', title: 'Could a Robot Survive a Night on Mars?', at: '2026-11-09T11:30:00.000Z', atLondon: 'Mon 9 Nov 2026 11:30 GMT', type: 'short'},
        {key: 'OWB:025:S:TtgHNLXfDSs', title: 'Why Did a 90-Day Mars Rover Last 14 Years?', at: '2026-11-11T11:30:00.000Z', atLondon: 'Wed 11 Nov 2026 11:30 GMT', type: 'short'},
        {key: 'HOS:007', title: 'Why Vaccines Are Named After a Cow', at: '2026-11-12T18:00:00Z', atLondon: 'Thu 12 Nov 2026 18:00 GMT', type: 'long'},
      ],
    },
    moved: [
      {key: 'OWB:031', title: 'What Happens When Earths Magnetic Field Flips', from: 56, to: 67, milestones: 1},
      {key: 'OWB:032', title: 'What Would Happen If You Landed On Titan', from: 56, to: 67, milestones: 1},
    ],
    films: [
      {film: 'OWB:031', title: 'What Happens When Earths Magnetic Field Flips', jobs: 2, closed: true,
        from: 56, to: 67, milestones: 1, status: '56% → 67%', pct: 67, stage: 'edit', stageLabel: 'edit',
        doneCount: 6, total: 9, pctReason: '6 of 9 stages · edit still open',
        doneToday: 1, left: 0, blocked: 0, earlierDone: 4,
        items: [{id: 'J2100', title: '031 edit polish', status: 'done', when: 'today', stage: 'edit'}]},
      {film: 'OWB:032', title: 'What Would Happen If You Landed On Titan', jobs: 4, closed: true,
        from: 56, to: 67, milestones: 1, status: '56% → 67%', pct: 67, stage: 'picture', stageLabel: 'picture',
        doneCount: 6, total: 9, pctReason: '6 of 9 stages · picture still open',
        doneToday: 1, left: 3, blocked: 1, earlierDone: 12,
        blockedWhy: 'Will run automatically after J2141 (032 picture harvest)',
        items: [
          {id: 'J2141', title: '032 picture harvest', status: 'claimed', stage: 'picture', progress: {step: 1, of: 3}},
          {id: 'J2142', title: '032 pebble ruler review', status: 'blocked', stage: 'picture', waitKind: 'after',
            after: 'J2141', why: 'Will run automatically after J2141 (032 picture harvest)'},
          {kind: 'stage', stage: 'qa', status: 'todo', title: 'Chief QA — not started', state: 'unknown'},
          {id: 'J2110', title: 'Titan Short v11 cover', status: 'done', when: 'today', stage: 'thumbs'},
          {id: 'J2109', title: '032 spectrum stills review', status: 'done', when: 'yesterday', stage: 'picture'},
        ]},
      // 033 had jobs but no stage closed — not in moved[].
      {film: 'OWB:033', title: 'Why Knocked-Sideways Uranus Has 21-Year Winters', jobs: 1, closed: false,
        status: 'worked on, no stage closed — still in picture (56%)', pct: 56, stage: 'picture', stageLabel: 'picture',
        doneCount: 5, total: 9, pctReason: '5 of 9 stages · picture still open',
        doneToday: 1, left: 0, blocked: 0, earlierDone: 2,
        items: [{id: 'J2200', title: 'Chief: resolve 033 picture orphan-review', status: 'done', when: 'today', stage: 'picture'}]},
    ],
    studio: [
      {id: 'J2290', title: 'Daily analytics capture', status: 'done', when: 'today', by: 'gemini'},
      {id: 'J2291', title: 'House rules condition check', status: 'done', when: 'today', by: 'codex'},
    ],
  };
  const composeP24 = b => t.last24Section(b) + t.workingOnNow(b) + t.p24Totals(b);
  const card = composeP24({progress24h: p24});
  assert(card.includes('Video jobs finished') && card.includes('30 of 57 jobs were on videos'), 'headline stats stay');
  assert(card.includes('Videos that had work') && card.includes('p24-film-card'), 'films render as cards');
  assert(card.includes('OWB 031') && card.includes('56% → 67%'), 'moved films show the % change');
  assert(card.includes('J2141') && card.includes('1 of 3') && card.includes('in progress'), 'in-progress jobs stay visible');
  assert(!card.includes('>claimed<') && !card.includes('claimed</span>'), 'raw claimed status is not shown');
  assert(card.includes('J2200') && card.includes('OWB 033') && card.includes('56%'), 'no-stage-closed films still show their pct and id');
  assert(card.includes('Studio-wide') && card.includes('J2290') && card.includes('Daily analytics capture'), 'studio-wide jobs fold at the bottom');
  assert(!card.includes('Where the work went'), 'old count+last summary is gone');
  // Glance strip: numbers only — can't-run detail moved to Needs attention on Overview.
  assert(card.includes('p24-glance') && card.includes('Done today') && card.includes('Left to go live') && card.includes("Can't run yet"),
    'glance strip shows done today, left, and cannot-run counts');
  assert(!card.includes('p24-glance-fold') && !card.includes('overview-attention'),
    'progress24h glance stays numbers-only; Needs attention lives on Overview');
  assert(!card.includes('Next to go live') && !card.includes('overview-next-live'),
    'progress24h no longer mixes Next to go live into Last 24 hours');
  // Compact film row; full checklist expands from the row (Ben, 6 Nov ~23:07).
  // After-waits are not Ben-facing, so Can't run counts 0 even when Left still lists them.
  assert(card.includes('6 of 9 stages') && card.includes('Done 1') && card.includes('Left 3') && card.includes('Can&#39;t run 0'),
    'film cards show one-line stage / done / left / can\'t-run without opening anything');
  assert(card.includes('p24-film-bar') && card.includes('p24-film-meta') && card.includes('p24-film-summary'),
    'compact resting row keeps id, title, percent, progress bar, and meta');
  assert(card.includes('p24-check-fold') && card.includes('Jobs checklist') && card.includes('p24-film-expand'),
    'full checklist sits behind a row expand control');
  assert(!/<details[^>]*p24-check-fold[^>]*\sopen/i.test(card), 'film checklists stay closed by default');
  assert(card.includes('Will run automatically after J2141 (032 picture harvest)') && card.includes('p24-job-why'),
    "will-run-after explanation stays on the expanded checklist row");
  assert(card.includes('p24-job-spinner') && card.includes('is-done') && card.includes('is-progress') && card.includes('is-waiting'),
    'jobs render as a checklist with done, in-progress spinner and waiting marks');
  assert(card.includes('is-done-yesterday') && card.includes('data-job-state="done-yesterday"'),
    "yesterday's finished jobs use a gray tick, not today's green");
  assert(card.includes('Chief QA — not started') && card.includes('is-stage'),
    'leftover stages without a job show as unchecked rows with no invented job id');
  assert(card.includes('12 earlier jobs already done'), 'older finished jobs fold into a muted earlier note');
  assert(card.includes('data-job-state="done"') && card.includes('data-job-state="progress"') && card.includes('data-job-state="waiting"'),
    'checklist states are marked for done, in progress and waiting');
  assert(card.includes('J2142') && card.includes('after earlier work') && !card.includes('>blocked<'),
    'after-wait jobs stay unchecked with a workflow note, not raw blocked');
  assert(!/<input\b[^>]*type=["']?checkbox/i.test(card) && !/onclick=|role=["']checkbox["']/i.test(card),
    'checklist is display-only — no interactive checkbox or click handler');
  assert(card.includes('p24-job-stage') && card.includes('thumbs') && card.includes('picture'), 'stage labels stay on the right');
  assert(/p24-studio[\s\S]*p24-check[\s\S]*J2290/.test(card) || (card.includes('Studio-wide') && card.includes('is-done') && card.includes('J2290')),
    'studio-wide jobs use the same checklist treatment');
  // Older snapshots with only moved[] still render cards.
  const legacy = composeP24({progress24h: {hours: 24, jobsDone: 3, videoJobs: 2, milestones: 1, moved: p24.moved.slice(0, 1), films: []}});
  assert(legacy.includes('p24-film-card') && legacy.includes('OWB 031') && legacy.includes('56% → 67%'), 'legacy moved-only snapshots still show a film card');
  // Live board.json shape on 6 Nov: non-empty older films[] (count+last, no items/status) plus moved[] with 031 missing from films.
  const liveLegacy = composeP24({progress24h: {
    hours: 24, jobsDone: 57, videoJobs: 30, otherJobs: 27, milestones: 3,
    moved: [
      {key: 'OWB:031', title: 'What Happens When Earths Magnetic Field Flips', from: 56, to: 67, milestones: 1},
      {key: 'OWB:032', title: 'What Would Happen If You Landed On Titan', from: 56, to: 67, milestones: 1},
      {key: 'OWB:033', title: 'Why Knocked-Sideways Uranus Has 21-Year Winters', from: 44, to: 56, milestones: 1},
    ],
    films: [
      {film: 'OWB:032', title: 'What Would Happen If You Landed On Titan', jobs: 4, last: 'Titan Short v11 cover'},
      {film: 'OWB:033', title: 'Why Knocked-Sideways Uranus Has 21-Year Winters', jobs: 2, last: 'Chief: resolve 033 picture orphan-review'},
    ],
  }});
  assert(liveLegacy.includes('OWB 031') && liveLegacy.includes('OWB 032') && liveLegacy.includes('OWB 033'), 'moved films missing from films[] still appear');
  assert(liveLegacy.includes('56% → 67%') && liveLegacy.includes('44% → 56%'), 'moved % change is copied onto legacy film cards');
  assert(!liveLegacy.includes('worked on, no stage closed'), 'films that closed a stage do not say no stage closed');
  assert(liveLegacy.includes('Titan Short v11 cover') && liveLegacy.includes('Chief: resolve 033 picture orphan-review'),
    'until items[] exist, the last job title remains the fallback line');
  assert(liveLegacy.includes('p24-check') && liveLegacy.includes('is-open'),
    'legacy last-title fallback still shows as an open checklist row');
  const ov = t.overview({tracker: {videos: []}, progress24h: p24, machines: {machines: []}}, Date.parse('2026-11-06T19:41:00Z'));
  assert(ov.includes('p24-film-card') && ov.includes('Last 24 hours'), 'Overview includes the film job cards');
  assert(ov.includes('p24-check') && ov.includes('data-job-state="progress"'), 'Overview checklist marks survive the full overview render');
  assert(ov.includes('p24-glance') && !ov.includes('Next to go live') && !ov.includes('overview-next-live'),
    'Overview glance strip stays; Next to go live stays off home');
  // After-only boards must not raise Needs attention (Ben, 6 Nov ~23:20).
  assert(!ov.includes('overview-attention') && !ov.includes('Needs attention'),
    'pipeline after-waits alone do not open Needs attention');
  assert(ov.indexOf('overview-machines') < ov.indexOf('overview-activity'),
    'Machines sit above Active jobs');
  assert(ov.indexOf('overview-activity') < ov.indexOf('overview-working'),
    'Active jobs sit above Working on now');
  assert(ov.indexOf('overview-working') < ov.indexOf('overview-last24'),
    'Working on now sits above Last 24 hours');
  assert(ov.includes('overview-working') && !ov.includes('overview-p24-stats'),
    'Working on now stays on Home; Studio totals moved to Agents (Ben, 30 Nov: the board is very busy)');
  assert(!ov.includes('overview-agents') && !ov.includes('overview-feature'),
    'Overview home omits Agents cards and the Ready-for-review feature block');
  assert(!/<details[^>]*p24-check-fold[^>]*\sopen/i.test(ov),
    'film checklists stay closed by default');

  // Focus filter (Ben, 6 Nov evening): Overview film cards = studio focus (+ active work); glance matches those cards.
  const focusedBoard = {
    owb: {focus: ['032', 'OWB:032', '031', 'OWB:031', '033', 'OWB:033']},
    progress24h: {
      ...p24,
      moved: [
        ...p24.moved,
        {key: 'OWB:024', title: 'Old Venus film', from: 80, to: 89, milestones: 1},
        {key: 'HOS:006', title: 'Old HOS film', from: 70, to: 78, milestones: 1},
      ],
      films: [
        ...p24.films,
        {film: 'OWB:024', title: 'Old Venus film', jobs: 2, closed: true, from: 80, to: 89, milestones: 1,
          status: '80% → 89%', doneToday: 2, left: 9, blocked: 4, items: []},
        {film: 'HOS:006', title: 'Old HOS film', jobs: 1, closed: true, from: 70, to: 78, milestones: 1,
          status: '70% → 78%', doneToday: 1, left: 8, blocked: 3, items: []},
        {film: 'OWB:ASK:J1356.2', title: 'Housekeeping', jobs: 0, doneToday: 0, left: 9, blocked: 0,
          items: [{kind: 'stage', stage: 'topic', status: 'todo', title: 'topic — not started'}]},
      ],
      glance: {doneToday: 208, left: 208, blocked: 53, blockedJobs: [
        {id: 'J2142', film: 'OWB:032', title: '032 pebble ruler review', status: 'blocked', waitKind: 'after',
          why: 'Will run automatically after J2141 (032 picture harvest)'},
        {id: 'J024x', film: 'OWB:024', title: '024 leftover', status: 'blocked'},
      ], nextLive: p24.glance.nextLive},
    },
  };
  const focused = composeP24(focusedBoard);
  assert(focused.includes('Working on now'), 'focus mode labels the film stack as working on now');
  assert(focused.includes('OWB 031') && focused.includes('OWB 032') && focused.includes('OWB 033'), 'focus films stay on Overview');
  assert(!focused.includes('OWB 024') && !focused.includes('HOS 006') && !focused.includes('OWB ASK'),
    'non-focus films without claimed work and housekeeping keys are not shown as Overview cards');
  assert(!focused.includes('Old Venus film') && !focused.includes('Housekeeping'),
    'non-focus titles do not appear on Overview film cards');
  // Glance totals come from the three focus cards (1+1+1 done today, 0+3+0 left); after-waits are not Ben can't-run.
  assert(/<b>3<\/b><span>Done today<\/span>/.test(focused), 'glance done-today matches the focus films on screen');
  assert(/<b>3<\/b><span>Left to go live<\/span>/.test(focused), 'glance left matches the focus films on screen');
  assert(/<b>0<\/b><span>Can't run yet<\/span>/.test(focused), 'glance can\'t-run ignores pipeline after-waits');
  assert(!focused.includes('Could a Robot Survive on Mars?'), 'next-to-go-live titles are not mixed into Last 24 hours / Working on now');
  const focusedOv = t.overview({tracker: {videos: []}, machines: {machines: []}, ...focusedBoard}, Date.parse('2026-11-06T19:41:00Z'));
  assert(!focusedOv.includes('Needs attention') && !focusedOv.includes('overview-attention'),
    'after-wait glance jobs do not raise Needs attention');

  // Working-on-now active-work marker (Ben, 6 Nov ~22:58 / ~23:07): green pulse only when a film has a claimed job.
  const activeCard = t.p24FilmCard({
    film: 'OWB:032', title: 'What Would Happen If You Landed On Titan', status: '56% → 67%', from: 56, to: 67,
    items: [{id: 'J2141', title: '032 picture harvest', status: 'claimed', stage: 'picture'}],
  });
  assert(activeCard.includes('p24-working-dot') && activeCard.includes('is-working'),
    'claimed/in-progress film card shows the top-left working marker');
  assert(activeCard.includes('aria-label="A job is in progress on this film"'),
    'working marker has an accessible name');
  assert(activeCard.includes('p24-check-fold') && activeCard.includes('p24-film-summary') && activeCard.includes('Jobs checklist'),
    'working film row expands to the jobs checklist');
  assert(activeCard.includes('p24-job-spinner') && activeCard.includes('data-job-state="progress"'),
    'expanded in-progress checklist row shows a spinner mark');
  assert(t.p24FilmHasActiveWork({film: 'OWB:032', items: [{id: 'J2141', status: 'claimed'}]}),
    'helper treats claimed checklist jobs as active work');
  const waitingCard = t.p24FilmCard({
    film: 'OWB:032', title: 'Titan', status: '56% → 67%',
    items: [{id: 'J2142', title: '032 pebble ruler review', status: 'blocked', waitKind: 'after',
      why: 'Will run automatically after J2141 (032 picture harvest)'}],
  });
  assert(!waitingCard.includes('p24-working-dot') && !waitingCard.includes('is-working'),
    'will-run-after / waiting films do not get the working marker');
  assert(waitingCard.includes('p24-check-fold') && waitingCard.includes('Will run automatically after J2141'),
    'waiting films still expand to show will-run-after on the checklist');
  assert(waitingCard.includes('Can&#39;t run 0'), 'after-waits do not inflate the film Can\'t run count');
  const openCard = t.p24FilmCard({
    film: 'OWB:031', title: 'Magnetic Field',
    items: [{id: 'J1914', title: 'queued picture job', status: 'open', stage: 'picture'}],
  });
  assert(!openCard.includes('p24-working-dot') && !openCard.includes('is-working'),
    'open/queued jobs alone do not get the working marker');
  const doneCard = t.p24FilmCard({
    film: 'OWB:033', title: 'Uranus',
    items: [{id: 'J2200', title: 'done job', status: 'done', when: 'today'}],
  });
  assert(!doneCard.includes('p24-working-dot'), 'done-only films do not get the working marker');
  const emptyCard = t.p24FilmCard({film: 'OWB:034', title: 'Empty', items: []});
  assert(!emptyCard.includes('p24-check-fold') && emptyCard.includes('<article'),
    'films with no jobs stay a compact article with no expand control');
  // Live claimed job on the board still lights the card even if progress24 items lag.
  const liveBoard = {
    tracker: {videos: [v({key: 'OWB:032', title: 'Titan', jobs: [{id: 'Jlive', status: 'claimed', by: 'codex'}]})]},
    owb: {jobs: [{id: 'Jlive', status: 'claimed', by: 'codex', film: '032', repo: 'owb', title: '032 live claim'}]},
  };
  assert(t.p24FilmHasActiveWork({film: 'OWB:032', items: []}, liveBoard),
    'live claimed board job for the film counts as active work');
  assert(t.p24FilmCard({film: 'OWB:032', title: 'Titan', items: []}, liveBoard).includes('p24-working-dot'),
    'film card shows the marker from a live claimed board job');
  assert(card.includes('is-working') && card.includes('p24-working-dot') && card.includes('J2141'),
    'progressCard film with claimed J2141 carries the working marker');
  // CSS keeps the pulse for motion, static green for prefers-reduced-motion.
  const css = fs.readFileSync(path.join(__dirname, '../05_Analytics/kanban/studio_app.html'), 'utf8');
  assert(css.includes('p24-working-pulse') && css.includes('prefers-reduced-motion: no-preference'),
    'working-dot pulses only when motion is preferred');
  assert(/prefers-reduced-motion:\s*reduce[\s\S]*p24-working-dot[\s\S]*animation:\s*none/.test(css),
    'prefers-reduced-motion keeps a static green working-dot');
  assert(css.includes('overview-spin') && /prefers-reduced-motion:\s*no-preference[\s\S]*aj-icon::before[\s\S]*overview-spin/.test(css),
    'Active jobs circle spins when motion is preferred');
  assert(/prefers-reduced-motion:\s*no-preference[\s\S]*p24-job-spinner[\s\S]*overview-spin/.test(css),
    'expanded in-progress checklist spinner animates when motion is preferred');
  assert(/prefers-reduced-motion:\s*reduce[\s\S]*aj-icon::before[\s\S]*animation:\s*none/.test(css)
    && /prefers-reduced-motion:\s*reduce[\s\S]*p24-job-spinner[\s\S]*animation:\s*none/.test(css),
    'prefers-reduced-motion keeps Active jobs and checklist spinners static');
  // Tab bar is a flex footer on the viewport, not position:fixed mid-document (Ben, 6 Nov ~23:55).
  assert(/html\s*\{[^}]*height:\s*100dvh/.test(css) && /body\s*\{[^}]*display:\s*flex[^}]*flex-direction:\s*column/.test(css),
    'html/body use a 100dvh flex column app shell');
  assert(/body\s*\{[^}]*overflow:\s*hidden/.test(css), 'body does not scroll — main#view does');
  assert(/main#view\s*\{[^}]*overflow-y:\s*auto/.test(css) && /main#view\s*\{[^}]*min-height:\s*0/.test(css),
    'main#view is the scrolling pane above the tab bar');
  assert(/nav#nav\s*\{[^}]*flex:\s*0\s+0\s+auto/.test(css), 'tab bar is a non-shrinking flex footer');
  assert(!/nav#nav\s*\{[^}]*position:\s*fixed/.test(css),
    'tab bar is not position:fixed (iOS left it between Working and Studio totals)');
  assert(/safe-area-inset-bottom/.test(css), 'tab bar padding includes iPhone safe-area');
  assert(source.includes('scrollAppTop') && source.includes('pane.scrollTo'),
    'hash changes scroll the app-shell main pane, not window');

  // Tonight's Needs attention shape (Ben, 6 Nov ~23:20): after + parked-for-Chief + Chief: leftover → hide banner.
  const tonightBoard = {
    owb: {focus: ['032', '031', '033']},
    progress24h: {
      hours: 24, jobsDone: 10, videoJobs: 8, milestones: 1,
      glance: {doneToday: 2, left: 5, blocked: 4, blockedJobs: [
        {id: 'J0979', film: 'OWB:032', status: 'blocked', waitKind: 'after',
          why: 'Will run automatically after J2089 (032 picture harvest)'},
        {id: 'J2299', film: 'OWB:033', status: 'blocked', waitKind: 'blocker',
          title: '033 picture: correct source identities',
          why: 'Needs: parked for Chief: approve a specific R01 fallback or genuinely new bounded source approach'},
        {id: 'J2300', film: 'OWB:033', status: 'open', waitKind: 'after',
          why: 'Will run automatically after J2299 (033 picture: correct source identities)'},
        {id: 'J1754', film: 'OWB:031', status: 'blocked', waitKind: 'blocker', kind: 'chief',
          title: 'Chief: review workflow handoff',
          why: 'Needs: J1914 directly observed installed AND loaded relay'},
      ]},
      films: [
        {film: 'OWB:032', title: 'Titan', doneToday: 1, left: 1, blocked: 1, items: [
          {id: 'J0979', title: '032 Shorts B+C', status: 'blocked', waitKind: 'after',
            why: 'Will run automatically after J2089 (032 picture harvest)'},
        ]},
        {film: 'OWB:031', title: 'Magnetic Field', doneToday: 0, left: 1, blocked: 1, items: [
          {id: 'J1754', title: 'Chief: review workflow handoff', status: 'blocked', waitKind: 'blocker', kind: 'chief',
            why: 'Needs: J1914 directly observed installed AND loaded relay'},
        ]},
        {film: 'OWB:033', title: 'Uranus', doneToday: 1, left: 2, blocked: 2, items: [
          {id: 'J2299', title: '033 picture: correct source identities', status: 'blocked', waitKind: 'blocker',
            why: 'Needs: parked for Chief: approve a specific R01 fallback'},
          {id: 'J2300', title: '033 follow-on', status: 'open', waitKind: 'after',
            why: 'Will run automatically after J2299'},
        ]},
      ],
      moved: [],
    },
  };
  const tonightOv = t.overview({tracker: {videos: []}, machines: {machines: []}, ...tonightBoard}, Date.parse('2026-11-06T23:20:00Z'));
  assert(!tonightOv.includes('overview-attention') && !tonightOv.includes('Needs attention'),
    'tonight\'s after/Chief leftovers do not raise Needs attention');
  assert(/<b>0<\/b><span>Can't run yet<\/span>/.test(tonightOv), 'glance Can\'t run is 0 for tonight\'s non-Ben waits');
  assert(tonightOv.includes('Will run automatically after J2089') && tonightOv.includes('Will run automatically after J2299'),
    'sequential waits remain visible in the expanded film checklist');
  assert(tonightOv.includes('Can&#39;t run 0'), 'film rows do not count after/Chief waits as Can\'t run');
  // A real Ben UAT wait still raises Needs attention.
  const benWaitBoard = {
    owb: {focus: ['032']},
    progress24h: {
      hours: 24, jobsDone: 1, videoJobs: 1, milestones: 0,
      glance: {doneToday: 0, left: 1, blocked: 1, blockedJobs: [
        {id: 'J0999', film: 'OWB:032', status: 'blocked', waitKind: 'blocker', awaits_ben: true,
          title: '032 Final OK watch', why: 'Needs Ben: watch the finished cut in UAT and Approve or Request changes'},
      ]},
      films: [{film: 'OWB:032', title: 'Titan', doneToday: 0, left: 1, blocked: 1, items: [
        {id: 'J0999', title: '032 Final OK watch', status: 'blocked', waitKind: 'blocker', awaits_ben: true,
          why: 'Needs Ben: watch the finished cut in UAT and Approve or Request changes'},
      ]}],
      moved: [],
    },
  };
  const benOv = t.overview({tracker: {videos: []}, machines: {machines: []}, ...benWaitBoard}, Date.parse('2026-11-06T23:20:00Z'));
  assert(benOv.includes('overview-attention') && benOv.includes('Needs attention') && benOv.includes('J0999'),
    'a Ben UAT wait still appears in Needs attention');
  assert(benOv.includes('Needs Ben: watch the finished cut') && benOv.indexOf('overview-attention') < benOv.indexOf('overview-machines'),
    'Ben-facing banner sits above Machines and names the watch reason');
  assert(/<b>1<\/b><span>Can't run yet<\/span>/.test(benOv) && benOv.includes('Can&#39;t run 1'),
    'Ben UAT wait counts in glance and the film Can\'t run line');

  // Active non-focus film appears with pulse; Active jobs names the video (Ben, 6 Nov ~23:21 / ~23:33).
  const betelgeuseShort = v({
    key: 'OWB:029:S:heiGCnGKTkE', channel: 'OWB', number: '029', type: 'short',
    title: 'How Bright Will Betelgeuse Get When It Explodes?',
    jobs: [{id: 'J2311', status: 'claimed', by: 'cursor', title: '029 Short Betelgeuse cut', progress: {step: 1, of: 5}}],
  });
  const betelgeuseLong = v({
    key: 'OWB:029', channel: 'OWB', number: '029', type: 'long',
    title: 'Is Betelgeuse About to Explode?',
    jobs: [], // progress24h items empty — checklist must hydrate from the claimed Short job
  });
  const activeOutsideFocus = {
    models: {checkedAt: new Date(Date.parse('2026-11-06T23:21:00Z')).toISOString()},
    tracker: {videos: [
      betelgeuseLong,
      betelgeuseShort,
      v({key: 'OWB:032', title: 'What Would Happen If You Landed On Titan'}),
      v({key: 'OWB:031', title: 'What Happens When Earths Magnetic Field Flips'}),
      v({key: 'OWB:033', title: 'Why Knocked-Sideways Uranus Has 21-Year Winters'}),
    ]},
    owb: {
      focus: ['032', '031', '033'],
      jobs: [{id: 'J2311', status: 'claimed', by: 'cursor', film: '029', repo: 'owb',
        title: '029 Short Betelgeuse cut', claimedAt: new Date(Date.parse('2026-11-06T23:21:00Z')-5*6e4).toISOString(),
        progress: {step: 1, of: 5}, taskKeys: ['OWB:029:S:heiGCnGKTkE']}],
    },
    progress24h: {
      hours: 24, jobsDone: 4, videoJobs: 3, milestones: 1,
      glance: {doneToday: 3, left: 4, blocked: 0, blockedJobs: []},
      films: [
        {film: 'OWB:032', title: 'What Would Happen If You Landed On Titan', doneToday: 1, left: 1, blocked: 0,
          from: 56, to: 67, items: [{id: 'J0979', title: '032 wait', status: 'blocked', waitKind: 'after',
            why: 'Will run automatically after J2089'}]},
        {film: 'OWB:031', title: 'What Happens When Earths Magnetic Field Flips', doneToday: 1, left: 1, blocked: 0, items: []},
        {film: 'OWB:033', title: 'Why Knocked-Sideways Uranus Has 21-Year Winters', doneToday: 1, left: 2, blocked: 0, items: []},
        // Parent long with empty items — the bug: pulsed as a bare article with Left 0.
        {film: 'OWB:029', title: 'Is Betelgeuse About to Explode?', doneToday: 0, left: 0, blocked: 0,
          from: 89, to: 78, items: []},
      ],
      moved: [
        {key: 'OWB:032', title: 'What Would Happen If You Landed On Titan', from: 56, to: 67, milestones: 1},
        {key: 'OWB:029', title: 'Is Betelgeuse About to Explode?', from: 89, to: 78, milestones: -1},
      ],
    },
    machines: {machines: []},
  };
  const nowActive = Date.parse('2026-11-06T23:21:00Z');
  const activeOv = t.overview(activeOutsideFocus, nowActive);
  assert(activeOv.includes('OWB 032') && activeOv.includes('OWB 031') && activeOv.includes('OWB 033'),
    'focus films without claimed work still appear');
  assert(activeOv.includes('Is Betelgeuse About to Explode?') && activeOv.includes('How Bright Will Betelgeuse Get When It Explodes?'),
    'claimed work on a non-focus film adds that film to Working on now');
  assert(!activeOv.includes('Old Venus film'), 'films with only recent work stay off Working on now');
  assert(activeOv.includes('OWB 029 Short') && !activeOv.includes('heiGCnGKTkE'),
    'Short heading uses a readable label, not the raw YouTube id');
  const workingHtml = t.workingOnNow(activeOutsideFocus);
  assert(workingHtml.includes('is-working') && workingHtml.includes('p24-working-dot') && workingHtml.includes('OWB 029'),
    'non-focus film with claimed work gets the green pulsing marker');
  assert(!t.p24FilmCard(activeOutsideFocus.progress24h.films[0], activeOutsideFocus).includes('is-working'),
    '032 without claimed work has no working marker');
  assert(!t.p24FilmCard(activeOutsideFocus.progress24h.films[1], activeOutsideFocus).includes('is-working'),
    '031 without claimed work has no working marker');
  assert(!t.p24FilmCard(activeOutsideFocus.progress24h.films[2], activeOutsideFocus).includes('is-working'),
    '033 without claimed work has no working marker');
  // Parent long with empty progress24h items must still expand (Ben, 6 Nov ~23:33).
  const long029 = t.p24FilmCard(activeOutsideFocus.progress24h.films[3], activeOutsideFocus);
  assert(long029.includes('is-working') && long029.includes('p24-working-dot'),
    'parent long with empty items still pulses from the claimed Short job');
  assert(long029.includes('p24-check-fold') && long029.includes('p24-film-expand') && !/^[\s\S]*<article class="[^"]*is-working/.test(long029),
    'pulsing parent long is a closed details checklist, not a bare article');
  assert(long029.includes('J2311') && long029.includes('p24-job-spinner') && long029.includes('data-job-state="progress"'),
    'hydrated long checklist shows the in-progress job with a spinner');
  assert(long029.includes('Left 1') && !long029.includes('Left 0'),
    'hydrated long meta Left counts the claimed job, not the empty progress24h left:0');
  const short029 = t.p24FilmCard({film: 'OWB:029:S:heiGCnGKTkE', title: 'How Bright Will Betelgeuse Get When It Explodes?', items: []}, activeOutsideFocus);
  assert(short029.includes('p24-check-fold') && short029.includes('is-working') && short029.includes('J2311') && short029.includes('p24-job-spinner'),
    'Short row also expands with the in-progress job spinner');
  assert(short029.includes('OWB 029 Short') && short029.includes('Left 1'),
    'Short row uses a readable id and Left reflects the claimed job');
  assert((workingHtml.match(/p24-check-fold/g)||[]).length >= 3,
    '032 checklist plus both pulsing Betelgeuse rows use expand checklists');
  const aj = t.activityCard(activeOutsideFocus, nowActive);
  assert(aj.includes('aj-icon') && aj.includes('Cursor is working') && aj.includes('J2311'),
    'Active jobs still shows the running agent and job id');
  assert(aj.includes('How Bright Will Betelgeuse Get When It Explodes?') && aj.includes('OWB 029'),
    'Active job card names the video id and title, not a generic Video production label');
  assert(!/J2311 · Video production/.test(aj), 'Active job subline is not the generic category when a video is linked');
}
console.log('Last-24-hours film cards OK');

// Working on now checklist = run / hierarchy order, not raw job-id order (Ben, 7 Nov ~00:26).
{
  // Titan: J0979 waits on J2089 — prerequisite stays above even when listed first by id.
  const titan = t.p24SortFilmItems([
    {id: 'J0979', title: '032 Shorts B+C', status: 'blocked', waitKind: 'after',
      after: 'J2089', why: 'Will run automatically after J2089 (032 picture harvest)'},
    {id: 'J2089', title: '032 picture harvest', status: 'claimed', progress: {step: 1, of: 5}},
  ]);
  assert.deepEqual(titan.map(j => j.id), ['J2089', 'J0979'],
    'Titan: J2089 (prerequisite) appears above J0979 (waits after it)');
  const titanCard = t.p24FilmCard({
    film: 'OWB:032', title: 'What Would Happen If You Landed On Titan',
    items: [
      {id: 'J0979', title: '032 Shorts B+C', status: 'blocked', waitKind: 'after',
        after: 'J2089', why: 'Will run automatically after J2089 (032 picture harvest)'},
      {id: 'J2089', title: '032 picture harvest', status: 'claimed', progress: {step: 1, of: 5}},
    ],
  });
  assert(titanCard.indexOf('J2089') < titanCard.indexOf('J0979'),
    'expanded Titan checklist HTML keeps J2089 above J0979');

  // HOS 009: newer "Verify condition for JX" ids sit below their targets by number — must render above.
  const hosItems = [
    {id: 'J1275', title: 'HOS 009/010: merge PR #389', status: 'blocked', waitKind: 'blocker',
      progress: {step: 2, of: 4}},
    {id: 'J2033', title: 'HOS 009: Mint the remaining 20 approved HOS009 Quality rows',
      status: 'blocked', waitKind: 'blocker', stage: 'picture', progress: {step: 0, of: 3}},
    {id: 'J2034', title: 'HOS 009: review Quality mint', status: 'open', progress: {step: 0, of: 3}},
    {id: 'J2200', title: 'HOS 009: build tested tranche-2 Flow mint runner',
      status: 'blocked', waitKind: 'blocker', stage: 'picture', progress: {step: 5, of: 5}},
    {id: 'J2281', title: 'Verify condition for J0862', status: 'blocked', waitKind: 'blocker',
      recheck_of: 'J0862', progress: {step: 3, of: 3}},
    {id: 'J2293', title: 'Verify condition for J2200', status: 'blocked', waitKind: 'blocker',
      recheck_of: 'J2200', progress: {step: 3, of: 3}},
    {id: 'J2322', title: 'Verify condition for J2033', status: 'claimed',
      recheck_of: 'J2033', progress: {step: 0, of: 3}},
  ];
  const hos = t.p24SortFilmItems(hosItems);
  const hosIds = hos.map(j => j.id);
  assert(hosIds.indexOf('J2322') < hosIds.indexOf('J2033'),
    'HOS 009: Verify condition for J2033 appears above J2033');
  assert(hosIds.indexOf('J2293') < hosIds.indexOf('J2200'),
    'HOS 009: Verify condition for J2200 appears above J2200');
  assert(hosIds.indexOf('J2322') < hosIds.indexOf('J1275'),
    'in-progress verify is preferred among ready roots over older blocked jobs');
  // Title-only signal (no recheck_of) still orders correctly.
  const byTitle = t.p24SortFilmItems([
    {id: 'J2033', title: 'Mint rows', status: 'blocked', waitKind: 'blocker'},
    {id: 'J2322', title: 'Verify condition for J2033', status: 'claimed'},
  ]);
  assert.deepEqual(byTitle.map(j => j.id), ['J2322', 'J2033'],
    'title "Verify condition for JX" alone places the verifier above JX');
  const hosCard = t.p24FilmCard({film: 'HOS:009', title: 'HOS 009', items: hosItems.slice().reverse()});
  assert(hosCard.indexOf('J2322') < hosCard.indexOf('J2033')
    && hosCard.indexOf('J2293') < hosCard.indexOf('J2200'),
    'expanded HOS 009 checklist HTML is hierarchy order, not reverse id order');
  // afterChain from progress24 also orders multi-step waits.
  const chain = t.p24SortFilmItems([
    {id: 'J2143', title: '032 package', status: 'open', waitKind: 'after',
      after: 'J2142', afterChain: [{id: 'J2141'}, {id: 'J2142'}],
      why: 'Will run automatically after J2141 and J2142'},
    {id: 'J2142', title: '032 Shorts edit', status: 'open', after: 'J2141'},
    {id: 'J2141', title: '032 picture harvest', status: 'claimed'},
  ]);
  assert.deepEqual(chain.map(j => j.id), ['J2141', 'J2142', 'J2143'],
    'afterChain / after pipeline keeps A → B → C top to bottom');
}
console.log('Working checklist hierarchy order OK');

// Jobs running counts the jobs on video cards too (5 Nov 2026: Mini + MacBook both working showed as 1).
{
  const sb = {tracker: {videos: [v({key: 'OWB:032', jobs: [{id: 'J2176', status: 'claimed', by: 'codex'}]})]},
    owb: {jobs: [{id: 'J2165', status: 'claimed', by: 'macbook'}, {id: 'J2176', status: 'claimed', by: 'codex'}]}, models: {}};
  assert.equal(t.summary(sb, NOW).jobs.working, 2);
  assert.equal(t.summary({...sb, owb: {jobs: [{id: 'J2165', status: 'claimed'}]}}, NOW).jobs.working, 2);
}
console.log('Jobs running count checks OK');

// Ben, 8 Nov 2026: a re-sent cut shows what he flagged last time under the player.
{
  const b = {tracker: {videos: [{key: 'OWB:ASK:J2418', channel: 'OWB', number: '031', title: 'Solar wind Short', type: 'short', lane: 'ready',
    readyFor: 'Ben', version: 'v03', ask: {id: 'J2418'}, watch: {url: 'https://x/api/watch?v=a', version: 'v03'},
    pastNotes: [{version: 'v02', at: '2026-11-08T10:42:51Z', notes: [{t: '', text: 'like a rectangle and blurry above and below'}]}],
    fixedNotes: ['Rebuilt full-screen 1080x1920, no blurred bands']}]}};
  const page = t.uat(b, 'OWB:ASK:J2418');
  assert(page.includes('What you flagged last time') && page.includes('On v02') && page.includes('blurry above and below'),
    'the watch page lists the earlier change notes');
  assert(page.includes('What the agents changed') && page.includes('no blurred bands'), 'and what the agents changed');
  const fresh = t.uat({tracker: {videos: [Object.assign({}, b.tracker.videos[0], {pastNotes: [], fixedNotes: []})]}}, 'OWB:ASK:J2418');
  assert(!fresh.includes('What you flagged last time'), 'a first-time cut has no past-problems box');
  // 10 Nov 2026 (phone): the box sits under the player and above the notes box and buttons, not a screen below them.
  assert(page.indexOf('class="past-problems"') > page.indexOf('class="player"'), 'the box is under the player');
  assert(page.indexOf('class="past-problems"') < page.indexOf('id="uat-notes"'), 'and above the notes box');
  // A re-cut Ben has not seen yet says what changed, without claiming he flagged anything.
  const recut = t.uat({tracker: {videos: [Object.assign({}, b.tracker.videos[0], {pastNotes: []})]}}, 'OWB:ASK:J2418');
  assert(recut.includes('What changed in this cut') && recut.includes('no blurred bands') && !recut.includes('What you flagged last time'),
    'a first-time re-cut is headed "What changed in this cut"');
  console.log('UAT past problems OK');
}


// Ben, 10 Nov 2026: "learn from our failures". The first-day check's verdict shows on the Overview and the video's page.
{
  const row = o => Object.assign({id: 'aaaaaaaaaaa', channel: 'OWB', format: 'short', title: 'Titan <b>Short</b>', wentLive: '2026-10-28T11:30Z',
    level: 'behind', word: 'Slow start', stage: 'not shown', stageText: 'YouTube has shown it to very few people so far', hours: 6,
    summary: '4 views at 6 h; Studio says the usual for us at this age is 40.', figures: 'views 4 · shown in feed 8',
    why: ['4 views at 6 h; Studio says the usual for us at this age is 40.', 'Studio ranks it 7 of 10 against our latest videos at the same age.'],
    differences: ['"Saturn" was in the title of 4 earlier Shorts.'], now: ['Read it again tomorrow.'], carry: ['Take the subject off the schedule.'],
    done: [{at: '2026-10-28T14:06Z', by: 'claudecode', text: 'tags set to search phrases'}], next: null}, o);
  const waiting = row({id: 'bbbbbbbbbbb', title: 'Mars long', format: 'long', wentLive: '2026-10-28T18:00Z', level: '', word: 'Not checked yet',
    stage: '', stageText: '', hours: null, summary: '', figures: '', why: [], differences: [], now: [], carry: [], done: [],
    next: {hours: 6, at: '2026-10-29T00:00Z', due: false, job: ''}});
  const old = row({id: 'ccccccccccc', title: 'Old Short', wentLive: '2026-10-20T11:30Z', level: 'ahead', word: 'Strong start', stage: '', stageText: '', done: []});
  const fb = {tracker: {videos: [v({key: 'OWB:032:S:x', type: 'short', youtube: {videoId: 'aaaaaaaaaaa', state: 'live', privacy: 'public', url: 'https://youtu.be/aaaaaaaaaaa'}})],
    firstDay: [waiting, row({}), old]}};
  const home = t.overview(fb, NOW);
  assert(home.includes('aria-label="First day"') && home.includes('Slow start') && home.includes('Not checked yet'), 'the Overview shows the recent checks');
  assert(!home.includes('Old Short') && home.includes('href="#firstday"') && home.includes('All 3'), 'an older check is one tap away, not on the Overview');
  assert(home.indexOf('aria-label="First day"') < home.indexOf('aria-label="Machines"'), 'First day sits above Machines');
  assert(!home.includes('<b>Short</b>') && home.includes('Titan &lt;b&gt;Short&lt;/b&gt;'), 'the title is escaped');
  assert(home.includes('tag amber') && home.includes('4 views at 6 h; Studio says the usual for us at this age is 40.'), 'a slow start is amber, with its numbers in one line');
  assert(home.includes('What is different about this one') && home.includes('What we did') && home.includes('Claude Code') && home.includes('tags set to search phrases'),
    'opened, the card says what is different and what was done');
  assert(home.includes('Next check Thu 29 Oct 00:00'), 'a video not read yet says when its check comes');
  assert(home.includes('#v=OWB%3A032%3AS%3Ax') && home.includes('https://youtu.be/aaaaaaaaaaa'), 'the card links to the video page and to YouTube');
  assert.equal(t.firstDayNext({next: {hours: 48, at: '2026-10-30T18:00Z', due: true}}), 'The 2-day check is due now');
  assert.equal(t.firstDayNext({next: {hours: 6, at: '2026-10-28T17:30Z', due: true}}), 'The 6-hour check is due now');
  assert.equal(t.firstDayNext({next: null}), '');
  // A weak start nobody has acted on says so; a good one does not ask for anything.
  assert(t.firstDayCard(row({done: []}), fb).includes('Nothing has been done about it yet.'));
  assert(t.firstDayCard(row({level: 'usual', word: 'As usual', done: [], stage: '', stageText: ''}), fb).includes('Nothing needed doing.'));
  assert(t.firstDayCard(row({level: 'fault', word: 'Fault'}), fb).includes('tag red'), 'a fault is red');
  // No recent check: the Overview has no First day section at all.
  assert(!t.overview({tracker: {videos: [], firstDay: [old]}}, NOW).includes('aria-label="First day"'), 'nothing recent, no section');
  assert(!t.overview({tracker: {videos: []}}, NOW).includes('aria-label="First day"'), 'a board without the panel still renders');
  // The full list and the video's own page.
  const all = t.firstDayPage(fb);
  assert(all.includes('Old Short') && all.includes('Strong start') && all.includes('tag green') && all.includes('Back to Overview'), 'the list page shows every check');
  assert(t.firstDayPage({tracker: {videos: []}}).includes('No video has been checked yet.'));
  const page = t.detail(fb, 'OWB:032:S:x');
  assert(page.includes('aria-label="First day"') && page.includes('data-disclosure="first-aaaaaaaaaaa-page" open') && !page.includes("Open the video's page"),
    'the video page shows its own check, open, without a link to itself');
  assert(!t.detail({tracker: {videos: fb.tracker.videos}}, 'OWB:032:S:x').includes('aria-label="First day"'), 'a video with no check has no block');
  console.log('First day panel OK');
}

// The plan (Ben, 14 Nov 2026): a card above First day, and #plan with the four sections.
{
  const plan = {
    id: 'longs-2026-11', title: 'Getting our long videos seen', goal: 'Long videos to thousands of views each.',
    why: ['Shown about 4,050 times.', 'About 2% clicked.', 'Watched 15% to 25%.', 'A long gets no such start.'],
    card: {
      title: 'Plan: getting our long videos seen',
      next: 'Next: Journey film, Tue 8 Dec',
      needs: '1 thing needs you: lock the every-planet film',
      score: 'No test film is public yet. Best long so far: 230 views',
    },
    steps: [
      {id: 'journey', name: 'Journey film (58 minutes)', what: 'A calm documentary.', when: 'Tue 8 Dec, 18:00', stand: 'Listing ready', needsYou: false, videoKey: '', jobs: ['J2859']},
      {id: 'planets', name: 'Every planet explained in 10 minutes', what: 'A complete tour.', when: 'No date yet', stand: 'Waiting for your lock', needsYou: true, videoKey: 'OWB:064', jobs: ['J2863']},
    ],
    results: [
      {id: 'early', name: 'Journey film', daysText: 'Day 6 of 14', views: '120', showings: 'no figure yet', clickRate: 'no figure yet', share: 'no figure yet', verdict: 'reading on', until: 'Mon 21 Dec'},
      {id: 'keep', name: 'Keep film', daysText: 'Day 14 of 14', views: '500', showings: '2,000', clickRate: '3%', share: '20%', verdict: 'Keep', until: ''},
      {id: 'more', name: 'Middle film', daysText: 'Day 14 of 14', views: '300', showings: '1,000', clickRate: '2%', share: '18%', verdict: 'One more', until: ''},
      {id: 'drop', name: 'Quiet film', daysText: 'Day 14 of 14', views: '40', showings: '400', clickRate: '1%', share: '10%', verdict: 'Drop or change', until: ''},
    ],
    baseline: {best: 'Best long so far: 230 views', showings: 'All 16 longs: about 4,050 showings (read 12 Nov)'},
    decisions: [
      {at: '14 Nov 2026', by: 'Ben', text: 'Pause new single-question long videos after the Pluto film.'},
      {at: '14 Nov 2026', by: 'Ben', text: 'Titles, descriptions and tags come from research.'},
    ],
  };
  const board = {plan: {updatedAt: '2026-11-14T23:08:00Z', plans: [plan]}, tracker: {videos: [], firstDay: [
    {id: 'aaaaaaaaaaa', channel: 'OWB', format: 'short', title: 'Recent', wentLive: '2026-10-28T11:30Z', level: 'ahead', word: 'Strong start', summary: 'Fine.', next: null},
  ]}};
  const home = t.overview(board, NOW);
  assert(home.includes('<b>Getting our long videos seen</b>') && home.includes('<h2>Plans</h2>'), 'one Plans card names each plan on its own line');
  assert(home.includes('Next: Journey film, Tue 8 Dec'), 'the card names the next date');
  assert(home.includes('1 thing needs you: lock the every-planet film'), 'the card says what needs Ben');
  assert(!home.includes('Best long so far'), 'the score so far lives on the plan page, not Home (Ben, 30 Nov: very busy)');
  assert(home.includes('href="#plan"'), 'a tap opens the plan page');
  // Ben, 22 Dec 2026: "clean up the board ... anything that's not used much, minimise it". Plans fold away under First day,
  // and the closed fold still says when one needs him.
  const planFold = home.slice(home.indexOf('data-disclosure="home-plans"'));
  assert(home.indexOf('aria-label="First day"') < home.indexOf('data-disclosure="home-plans"') && planFold.includes('aria-label="Plan"'), 'plans fold away under First day');
  assert(planFold.slice(0, planFold.indexOf('</summary>')).includes('1 thing needs you'), 'the closed fold says what needs Ben');
  assert(!home.includes('J2859') && !home.includes('J2863'), 'the overview card has no job numbers');
  const page = t.planPage(board);
  for (const heading of ['Why', "What we're doing and when", "How it's doing", 'Decisions']) {
    assert(page.includes(`<h2>${heading}</h2>`), 'the page has ' + heading);
  }
  assert(page.includes('Waiting for your lock') && page.includes('#v=OWB%3A064'), 'a step that needs Ben says so and links to its card');
  assert(page.includes('reading on') && page.includes('Mon 21 Dec'), 'before day 14 the row is still reading on, with the date');
  assert(page.includes('Keep') && page.includes('One more') && page.includes('Drop or change'), 'day 14 shows each verdict');
  assert(page.includes('no figure yet'), 'a missing figure says so');
  assert(!page.includes('>0<'), 'a missing figure is never shown as 0');
  assert(page.includes('Best long so far: 230 views') && page.includes('about 4,050 showings'), 'the baseline row is always there');
  assert(page.includes('Last updated'), 'the page says when the publish last wrote it');
  assert(page.indexOf('Pause new') < page.indexOf('Titles, descriptions'), 'decisions are newest first');
  assert(t.planPage({tracker: {videos: []}}).includes("The plan is not on the board yet."));
  console.log('Plan page OK');
}

// Channels (Ben, 10 Nov 2026: "is there a small part on the dashboard we can show what repos are plugged in ... and
// the ability that we can just add another repo"). Facts from board.channels (scripts/channel_cards.py).
{
  const ch = (o) => Object.assign({slug: 'owb', label: 'OWB', name: 'Orbit With Ben', short: 'Orbit', home: true, handle: '@OrbitWithBen',
    repo: 'someone/orbit-with-ben', wip: 5, here: true, ready: true, must: [], todo: [], rules: true}, o);
  const sky = ch({slug: 'night-sky', label: 'SKY', name: 'Night <b>Sky</b>', short: 'Sky', home: false, handle: '@NightSky', repo: '', wip: 2,
    todo: ['repo.url is empty: put the GitHub address in once the repo exists', 'studio/RULES.md: <i>its own rules</i>'], rules: false});
  const broken = ch({slug: 'deep', label: 'SEA', name: 'Deep Sea', short: 'Sea', home: false, handle: 'javascript:alert(1)', repo: 'not a repo',
    ready: false, must: ['studio/channel.json: picture_route must be one of flow_only, flow_first'], rules: null});
  const away = ch({slug: 'far', label: 'FAR', name: 'Far Away', short: 'Far', home: false, here: false, ready: null, rules: null, wip: null});
  const cb = {channels: [ch({todo: ['one thing']}), sky, broken, away], channelRoom: {left: 302, from: 367},
    tracker: {videos: [v({key: 'OWB:031', channel: 'OWB', lane: 'progress'}), v({key: 'OWB:032', channel: 'OWB', lane: 'progress'}),
      v({key: 'OWB:020', channel: 'OWB', lane: 'done', title: 'Older film', youtube: {state: 'live', privacy: 'public', videoId: 'o', publishAt: '2026-10-01T18:00:00Z'}}),
      v({key: 'OWB:025', channel: 'OWB', lane: 'done', title: 'Newest film', youtube: {state: 'live', privacy: 'public', videoId: 'n', publishAt: '2026-10-25T18:00:00Z'}}),
      v({key: 'SKY:001', channel: 'SKY', lane: 'progress', title: 'Orion'})]}};
  assert.deepEqual([...t.channelLight(ch({}))], ['green', 'running']);
  assert.deepEqual([...t.channelLight(ch({todo: ['a']}))], ['green', 'running'], 'housekeeping left is not a fault in the channel');
  assert.deepEqual([...t.channelLight(sky)], ['amber', 'being set up'], 'a channel with no repo yet is still being set up');
  assert.deepEqual([...t.channelLight(broken)], ['red', 'not ready']);
  assert.deepEqual([...t.channelLight(away)], ['', 'not checked here']);
  assert.deepEqual([...t.channelLight({slug: 'old', label: 'OLD', name: 'Old'})], ['', 'plugged in'], 'an older board.json carries only the names');

  const home = t.overview(cb, NOW);
  assert(home.includes('aria-label="Channels"') && home.includes('href="#channels"'), 'the Overview has a Channels section that opens the page');
  assert(home.indexOf('aria-label="Channels"') > home.indexOf('aria-label="Machines"'), 'it sits at the foot, under the work');
  assert(home.includes('<b>Orbit With Ben</b><span class="tag green">running</span>') && home.includes('<span class="tag red">not ready</span>'), 'one chip per channel with its light');
  assert(home.includes('Night &lt;b&gt;Sky&lt;/b&gt;') && !home.includes('Night <b>Sky</b>'), 'a channel name is escaped');
  assert(t.overview({tracker: {videos: []}}, NOW).includes('aria-label="Channels"'), 'a board with no channels field still names the channels it knows');

  const page = t.channelsPage(cb);
  assert(page.includes('<h1>Channels</h1>') && page.includes('href="#overview"'), 'the page has a title and a way back');
  assert.equal((page.match(/class="ov-card ch-card"/g) || []).length, 4, 'one card per channel');
  assert(page.includes('The studio can run this channel.') && page.includes('The studio cannot run this channel yet.'), 'each card says whether the studio can run it');
  assert(page.includes('does not hold this channel&#39;s files, so it was not checked'), 'a channel that is not on the publishing machine says so, without a fault');
  assert(page.includes('<a href="https://www.youtube.com/@OrbitWithBen" target="_blank" rel="noopener">@OrbitWithBen</a>'), 'a real handle links to YouTube');
  assert(!page.includes('href="https://www.youtube.com/javascript') && page.includes('javascript:alert(1)') && !page.includes('href="javascript'), 'anything else is shown as text, never as a link');
  assert(page.includes('<a href="https://github.com/someone/orbit-with-ben"') && !page.includes('github.com/not a repo'), 'only an owner/name repo is linked');
  assert(page.includes('No separate GitHub repo is needed.'), 'a channel with no repo yet says so');
  const own = t.channelCard(cb, cb.channels[0]);
  assert(own.includes('2 films now') && own.includes('<dt>Workload</dt><dd>Up to 5 films in work at a time</dd>'), 'films in production come from the same list as the Producing number');
  assert(own.includes('Newest film') && !own.includes('Older film'), 'the last video live is the newest public one');
  assert(t.channelCard(cb, sky).includes('1 film now') && !t.channelCard(cb, sky).includes('Last live'), 'a channel with nothing live has no last-live row');
  assert.equal(t.channelFacts(cb, away).producing, 0);
  assert(page.includes('What stops the studio running it') && page.includes('picture_route must be one of'), 'what stops a channel is in the open');
  assert(page.includes('data-disclosure="channel-night-sky-todo"') && page.includes('Housekeeping left · 2') && page.includes('&lt;i&gt;its own rules&lt;/i&gt;'), 'what is left is listed, closed, and escaped');
  assert(page.includes('Its own rules, on top of the studio&#39;s.') && page.includes('Its own rules file is still to write.'), 'whether it has its own rules');
  assert(page.includes('<h2>Add a channel</h2>') && (page.match(/<li><b>(You|Claude)<\/b>/g) || []).length === 5, 'the steps to add one, each marked with who does it');
  assert(page.includes('Create its YouTube channel, sign in to its YouTube Studio') && page.includes('Nothing on this page changes anything'), 'creating the repo and the sign-in are Ben\'s; the page writes nothing');
  assert(!/<button|<form|<input/.test(page), 'no control on the page can change anything');
  assert(page.includes('Not yet. 302 places') && page.includes('(down from 367)'), 'it says how far the studio is from running another channel');
  assert(t.channelsPage(Object.assign({}, cb, {channelRoom: {left: 0, from: 367}})).includes('Yes. The studio&#39;s own code no longer assumes'), 'and when it is ready');
  assert(!t.channelsPage({channels: cb.channels}).includes('Is the studio ready for another one?'), 'no figure, no claim');
  assert(t.channelsPage({}).includes('<h1>Channels</h1>'), 'the page renders with no channels field at all');
  console.log('Channels section OK');
}

// Ben, 10 Nov 2026: "when I click into the job, it's completely jargon ... I just want to see what it's doing".
{
  const video = v({key: 'OWB:025', number: '025', title: 'Could a Robot Survive on Mars?', jobs: [{id: 'J2510', status: 'claimed'}]});
  const working = {id: 'J2510', status: 'claimed', by: 'gemini', kind: 'assembly', title: 'Two Mars Shorts still show a raw video id on the end card: re-cut from disk, gate, watch',
    plain: 'Remove the stray letters from the end of two Mars Shorts before they air', remaining_action: 'Build and gate thu12_length_test_dust_v05.mp4 (N42gKBbD7tE)',
    claimedAt: new Date(NOW - 20 * 6e4).toISOString(), progress: {step: 1, of: 6, note: 'Diagnosed v01 and v02 gate failures'}, due: '2026-10-29T12:00:00Z', taskKeys: ['OWB:025']};
  const queued = {id: 'J2499', status: 'open', kind: 'assembly', title: 'HOS 013: build and test the Flow mint runner for the 71 rows',
    plain: "Build and test the tool that will make the Darwin film's pictures, without making any yet"};
  const noAgent = {id: 'J2455', status: 'open', title: 'Panel critique', plain: 'Checking the thumbnails with a panel'};
  const earlier = {id: 'J2512', status: 'open', title: 'Fix faults', plain: 'Fix a repeated shot and a frozen picture in two Shorts.'};
  const held = {id: 'J2513', status: 'blocked', title: 'Swap HZGTovJu_TQ', plain: 'Put the Monday Short you approved into its slot', after: 'J2512',
    hold: {type: 'dependency', condition: 'J2512 done', check_at: '2026-10-31T18:05:00Z'}, result: 'Waiting for: J2512'};
  const jb = {tracker: {videos: [video]}, models: freshModels, owb: {jobs: [working, queued, noAgent, earlier, held]},
    queueForecast: {jobs: {J2499: {agent: 'gemini', pos: 3, startAt: '2026-10-28T21:52Z'}}, noAgent: {J2455: 'waiting for cursor: out of credit until 2026-12-09'}}};

  // The job page: plain name first, then for, who, how far and due. No job number or raw title above the fold.
  const page = t.jobPage(jb, 'J2510', NOW), top = page.slice(0, page.indexOf('<details'));  // what Ben sees before opening anything
  assert(top.includes('<h1 class="uat-title">Remove the stray letters from the end of two Mars Shorts before they air</h1>'), 'the page is headed by what the job is doing');
  assert(top.includes('Working now') && top.includes('Gemini is working on it now') && top.includes('Step 1 of 6'), 'who has it and how far');
  assert(top.includes('#v=OWB%3A025') && top.includes('Could a Robot Survive on Mars?'), 'the video it is for, as a link');
  assert(top.includes('Due by') && top.includes('Thu 29 Oct 12:00'), 'when it is due, in London time');
  assert(!top.includes('J2510') && !top.includes('raw video id') && !top.includes('thu12_length_test') && !top.includes('claimed'), 'no job number, title or file name up top');
  assert(page.includes('J2510 · Two Mars Shorts still show a raw video id') && page.includes('thu12_length_test_dust_v05.mp4') && page.includes('Diagnosed v01 and v02 gate failures'),
    'the record as the agents wrote it is under Technical details');
  assert(page.includes('Back to Agents'));
  // A queued job says where it is in line; one whose agent is out says which.
  const q = t.jobPage(jb, 'J2499', NOW);
  assert(q.includes('In the queue') && /Number 3 in line for Gemini · starts about (?:\w+ )?21:52/.test(q) && q.includes('The studio itself, not one video'));
  assert.equal(t.jobQueueLine(jb, noAgent), 'Waiting for Cursor, which is out of credit right now');
  assert.equal(t.jobQueueLine({queueForecast: {noAgent: {x: 'waiting for claudecode'}}}, {id: 'x'}), 'Waiting for Claude Code to be free');
  assert.equal(t.jobQueueLine({}, {id: 'x'}), 'In the queue');
  // A waiting job says why in a sentence, naming the earlier job by what it does.
  const w = t.jobPage(jb, 'J2513', NOW);
  assert(w.includes('It is waiting for an earlier job to finish: fix a repeated shot and a frozen picture in two Shorts.') && w.includes('We look again') && w.includes('Sat 31 Oct 18:05'));
  assert(!t.jobPage(jb, 'J2513', Date.parse('2026-11-05T00:00:00Z')).includes('We look again'), 'a look-again date already past is not shown');
  assert.equal(t.jobWaiting(jb, {status: 'blocked', hold: {type: 'public'}}), 'It starts once the video is public on YouTube.');
  assert.equal(t.jobWaiting(jb, {status: 'blocked', hold: {type: 'test'}}), 'It is waiting for a YouTube test of two thumbnails or titles to finish.');
  assert.equal(t.jobWaiting(jb, {status: 'blocked', awaits_ben: [{what: 'watch'}]}), 'It is waiting for you to watch it or say yes.');
  assert.equal(t.jobWaiting(jb, {status: 'blocked', hold: {type: 'input', condition: "Ben's yes to delete the finished title test"}}), 'It is waiting for you to watch it or say yes.');
  assert.equal(t.jobWaiting(jb, {status: 'blocked', hold: {type: 'date'}}), 'It is waiting for a set date.');
  assert.equal(t.jobWaiting(jb, {status: 'blocked', awaits_ben: [], hold: {type: 'date'}}), 'It is waiting for a set date.', 'an empty list of questions is not a question for Ben');
  assert.equal(t.jobWaiting(jb, {status: 'blocked', result: 'parked for Chief: needs a ruling'}), 'It is waiting for the Chief to decide.');
  assert.equal(t.jobWaiting(jb, {status: 'blocked'}), 'It is waiting for something it needs before it can go on.');
  // A job that has gone, and text that needs escaping.
  assert(t.jobPage(jb, 'J9999', NOW).includes('That job has finished, or is no longer in the queue.'));
  assert(!t.jobPage({tracker: {videos: []}, owb: {jobs: [{id: 'Jx', status: 'open', plain: 'Fix <script>'}]}}, 'Jx', NOW).includes('<script>'), 'the page escapes its text');
  // Without a plain line the kind says what it is; never an empty name.
  assert.equal(t.jobPlain(null, {id: 'Jv', kind: 'vo', title: 'VO pass 2'}), 'Recording or checking the voice-over');
  assert.equal(t.jobPlain(null, {id: 'Jn'}), 'A studio task');
  assert.equal(t.jobPlain(jb, {id: 'J2510', title: 'short row from a video card'}), 'Remove the stray letters from the end of two Mars Shorts before they air', "a video's job row borrows the plain line from the queue");

  // The Agents tab lists work in three plain groups; rows open the job page.
  const tab = t.agents(jb, NOW);
  assert(/Working on now[\s\S]*Up next[\s\S]*Waiting for something first · 1/.test(tab), 'working, next, waiting');
  assert(!tab.includes('Job queue ·') && !tab.includes('Recorded status') && !tab.includes('Recorded job metadata'), 'the old jargon list is gone');
  assert(tab.includes('href="#agents&job=J2510"') && tab.includes('Gemini is working on it · step 1 of 6'), 'a working row says who and how far');
  assert(tab.includes('Number 3 in line for Gemini') && tab.includes('Waiting for an earlier job'), 'a queued row says its place; a waiting row says what for');
  assert(tab.indexOf("Build and test the tool that will make the Darwin film") < tab.indexOf('Checking the thumbnails with a panel'), 'the job starting soonest is first in Up next');
  assert(tab.includes('Working on: remove the stray letters from the end of two Mars Shorts before they air'), 'the agent team says what Gemini is doing');
  const many = {...jb, owb: {jobs: Array.from({length: 8}, (_, i) => ({id: 'Jq' + i, status: 'open', plain: 'Queued job ' + i}))}};
  assert(t.agentQueue(many, NOW).includes('3 more in the queue'), 'a long queue shows five, the rest one tap away');
  assert(t.agentQueue({tracker: {videos: []}, owb: {jobs: []}}, NOW).includes('Nothing is being worked on right now.'));

  // The Overview's running-job card says what the job is doing; the Videos tab's studio job card too.
  const card = t.activityCard(jb, NOW);
  assert(card.includes('Gemini is working') && card.includes('Remove the stray letters from the end of two Mars Shorts before they air') && card.includes('OWB 025 · Could a Robot Survive on Mars?'));
  assert(!/>J2510 ·/.test(card), 'no job number in the card text');
  const sj = t.jobCard({id: 'J77', status: 'claimed', by: 'claude', title: 'kanban deploy', plain: 'Keeping the studio running smoothly'});
  assert(sj.includes('Keeping the studio running smoothly') && sj.includes('href="#agents&job=J77"') && !sj.includes('>J77<') && !sj.includes('kanban deploy'));
  // A published video's linked work reads as what is being done.
  const live = v({key: 'OWB:025', number: '025', title: 'Mars', lane: 'done', youtube: {state: 'live', privacy: 'public', videoId: 'abc'}, jobs: [{id: 'J2510', status: 'claimed', title: 'raw title', remaining_action: 'Build and gate'}]});
  t.setBoard(jb);
  const vp = t.detail({...jb, tracker: {videos: [live]}}, 'OWB:025');
  assert(vp.includes('Remove the stray letters from the end of two Mars Shorts before they air · Working'), 'linked work is in plain words');
  t.setBoard(null);
  console.log('Jobs in plain words OK');
}

// Ben, 10 Nov 2026: the old board page (/board) is retired. The Studio app now keeps the old /#k= key itself.
{
  const store = {}, replaced = [];
  const ctx = {Date, Intl, URLSearchParams, console, document: {getElementById: () => ({})}, window: {},
    location: {hash: '#k=AbCdEfGh_1234-xyz', pathname: '/', search: ''},
    localStorage: {setItem: (k, v2) => { store[k] = v2; }, getItem: k => store[k] || null},
    history: {replaceState: (a, b, url) => replaced.push(url)}};
  vm.createContext(ctx);
  vm.runInContext(source.slice(0, source.indexOf(hook)) + '\n})();', ctx);
  assert.equal(store['studio-board-key'], 'AbCdEfGh_1234-xyz', 'the key from an old link is kept for the buttons');
  assert.deepEqual(replaced, ['/'], 'and taken out of the address bar');
  assert(!source.includes('location.replace("/board"'), 'nothing is handed to the retired page');
  // A link without a key, or a private window with no storage, changes nothing and does not throw.
  const plain = {Date, Intl, URLSearchParams, console, document: {getElementById: () => ({})}, window: {}, location: {hash: '#videos'}};
  vm.createContext(plain);
  vm.runInContext(source.slice(0, source.indexOf(hook)) + '\n})();', plain);
  const noStore = {Date, Intl, URLSearchParams, console, document: {getElementById: () => ({})}, window: {}, location: {hash: '#k=AbCdEfGh_1234'}};
  vm.createContext(noStore);
  vm.runInContext(source.slice(0, source.indexOf(hook)) + '\n})();', noStore);
  console.log('Old board key hand-off OK');
}

// J2856: 10-minute /api/checks failure guard shows "ticks not read since HH:MM" on Overview, Review and Videos.
{
  const staleBoard = {
    tracker: {videos: []},
    owb: {jobs: []},
    models: {checkedAt: '2026-10-28T19:55:00Z', fresh: true, models: []},
    checksStatus: {ok: false, stale: true, lastReadAt: '2026-10-28T19:13:00Z', sinceHm: '19:13', message: 'ticks not read since 19:13'},
  };
  const ov = t.overview(staleBoard, NOW);
  const rv = t.renderTab('review', staleBoard, NOW);
  const vd = t.renderTab('videos', staleBoard, NOW);
  assert(ov.includes('ticks not read since 19:13'), 'Overview shows ticks not read since HH:MM');
  assert(rv.includes('ticks not read since 19:13'), 'Review shows ticks not read since HH:MM');
  assert(vd.includes('ticks not read since 19:13'), 'Videos shows ticks not read since HH:MM');
  assert.equal(t.overviewModel(staleBoard, NOW).status.text, 'Attention needed', 'stale ticks mark Overview status as Attention needed');
  const healthyBoard = {...staleBoard, checksStatus: {ok: true, stale: false}};
  assert(!t.overview(healthyBoard, NOW).includes('ticks not read since'), 'healthy board hides the stale ticks banner');
  console.log('Ticks-not-read guard OK');
}

// J3028 preserves main's stale-date and weekly-reset regression coverage using the reviewed Used display.
const curFresh = t.poolMeter('cursor', {unit: '%', latest: {left: 0, total: 100, at: new Date(NOW).toISOString(), note: 'Weekly included usage 100% used (Grok Bot 54%, Cursor 46%); weekly resets 19 Nov; $1.06 used this month (resets 1 Dec)'}}, {}, NOW);
assert.equal(curFresh.fig, '100% used'); assert(curFresh.timeDetail.includes('19 Nov')); assert(!curFresh.timeDetail.includes('1 Dec'));
const oldNineNov = t.poolMeter('cursor', {unit: '%', latest: {left: 0, total: 100, at: '2026-11-09T08:30:00Z', note: 'weekly resets 12 Nov'}}, {}, Date.parse('2026-11-17T10:00:00Z'));
assert.equal(oldNineNov.fig, '100% used · 9 Nov'); assert(oldNineNov.note.includes('last read 9 Nov')); assert.equal(oldNineNov.tone, 'amber');
const oldVertex = t.poolMeter('vertex', {unit: 'GBP', latest: {left: 144.66, at: '2026-11-13T08:30:30Z'}}, {}, Date.parse('2026-11-17T10:00:00Z'));
assert(oldVertex.fig.includes('13 Nov') && oldVertex.note.includes('last read 13 Nov'), oldVertex.note);

// J3024 regressions run against each independently rendered page.
{
 const now = Date.parse('2026-11-17T13:00Z');
 const plan = {tiers: {claude: [{name:'Current', quotaId:'q1', current:true, allow:100, gbp:180}, {name:'Cheaper', allow:50, gbp:90}]}};
 const week = (peak, inCycle) => ({firstAt:'2026-11-01T00:00Z',peakUsed:peak,hitLimit:peak>=100,inCycle,quotaId:'q1',partial:false});
 const pool = {unit:'%',since:'2026-11-01',renews:'2026-12-01',latest:{at:'2026-11-17T12:00Z',left:80,total:100,note:'weekly resets Wednesday 10:00 AM'},weeklyHistory:[week(90,false),week(20,true),week(20,true)]};
 const meter = p => t.poolMeter('claude', p, plan, now);
 assert(!meter(pool).verdict.includes('Could drop'), 'prior comparable high week vetoes unsafe downgrade');
 pool.weeklyHistory[0].peakUsed=20;
 assert(meter(pool).verdict.includes('Could drop'), 'verified comparable low complete history can support advice');
 pool.weeklyHistory[0].quotaId='old-plan';
 assert(meter(pool).verdict.includes('plan/allowance changed'), 'changed quota cannot be compared as the same percentage');
 delete pool.weeklyHistory[0].quotaId;
 assert(meter(pool).verdict.includes('unknown'), 'unidentified quota withholds advice');
 const expired = t.poolMeter('codex',{unit:'%',latest:{at:'2026-11-17T12:00Z',left:0,total:100,note:'weekly resets Tue 17 Nov 23:22Z'}},{},Date.parse('2026-11-18T01:00Z'));
 assert.equal(expired.timeShare,null);
 assert.equal(expired.verdict,'');
 assert(/historical.*awaiting refreshed/.test(expired.paceWord));
 const near = t.poolMeter('claude',{unit:'%',latest:{at:'2026-11-17T12:00Z',left:6,total:100,note:'weekly resets Wednesday 10:00 AM'}},{},now);
 assert(!near.paceWord.includes('at limit'), '94% is near limit, never exhaustion');
}

// J3024 follow-up: reset parsing agrees with explicit provider clocks and years.
{
 const cases = [
  ['weekly resets 18 Nov 2026 10:00Z','2026-11-18T08:00Z','2026-11-18T10:00Z'],
  ['weekly resets Wednesday 10:00 UTC','2026-07-07T12:00Z','2026-07-08T10:00Z'],
  ['weekly resets Wednesday 10:00 GMT','2026-07-07T12:00Z','2026-07-08T10:00Z'],
  ['weekly resets Wednesday 10:00 AM','2026-07-07T12:00Z','2026-07-08T09:00Z'],
  ['weekly resets 2 Jan 2027 10:00Z','2026-12-31T12:00Z','2027-01-02T10:00Z'],
  ['weekly resets Jan 2 2027 10:00 UTC','2026-12-31T12:00Z','2027-01-02T10:00Z'],
  ['weekly resets 2 Jan 2026 10:00Z','2026-12-31T12:00Z','2026-01-02T10:00Z'],
 ];
 for (const [note,at,end] of cases) assert.equal(t.parseWeeklyReset(note,Date.parse(at)).endMs,Date.parse(end),note);
 const p={unit:'%',latest:{at:'2026-11-18T08:00Z',left:0,total:100,note:cases[0][0]}};
 assert(t.poolMeter('codex',p,{},Date.parse('2026-11-18T09:00Z')).timeShare>0,'before actual reset is current');
 assert.equal(t.poolMeter('codex',p,{},Date.parse('2026-11-18T10:01Z')).timeShare,null,'after actual reset is historical');
 // Actual unverified subscription metadata must neither hide Time nor the recorded decision.
 const plans=JSON.parse(fs.readFileSync(path.join(__dirname,'../05_Analytics/ai_spend/plans.json'))).subscriptions;
 const now=Date.parse('2026-11-18T09:00Z');
 const flow={unit:'credits',latest:{at:'2026-11-18T08:00Z',left:24500,total:25000},series:[]};
 const c={plans,pools:{flow},tiers:{flow:[{current:true,allow:25000,gbp:189.99,verified:false}]}};
 assert.equal(t.poolMeter('flow',flow,c,now).timeShare,null,'unknown allowance start cannot borrow unverified billing');
 let html=t.agents({credits:c,models:{models:[]},owb:{jobs:[]}},now);
 assert(html.includes('Time unavailable'),'explicit unavailable Time row');
 assert(html.includes('keep Ultra') && html.includes('then review'),'Ben decision visible without computed verdict');
 const known={...flow,allowanceWindow:{verified:true,start:'2026-11-12T00:00Z',end:'2026-12-12T00:00Z'}};
 const state=t.poolMeter('flow',known,c,now);
 assert(state.timeShare>0 && state.timeShare<1,'verified allowance independent of unverified billing');
 assert(!state.verdict.includes('Could drop'),'allowance evidence does not verify billing or tiers');
 const el={unit:'credits',latest:{at:'2026-11-18T08:00Z',left:67893,total:121114},series:[]};
 const e=t.poolMeter('elevenlabs',el,{plans},now);
 assert.equal(e.timeShare,null,'reset end alone does not establish duration');
 const ehtml=t.agents({credits:{plans,pools:{elevenlabs:el}},models:{models:[]},owb:{jobs:[]}},now);
 assert(ehtml.includes('start unread'),'verified reset date survives unknown billing');
}
assert.equal(t.agentReason("Codex hit usage limit until 2026-11-17T23:22:00Z (verified in J2829 probe)"), "Out of usage, back Tue 17 Nov, 23:22");
assert.equal(t.agentReason("Claude said it's out of usage until 2026-11-18T07:50:00Z: four runs a day to save usage"), "Out of usage, back Wed 18 Nov, 07:50");
assert.equal(t.agentReason("usage limit", {until:"2026-07-01T12:00:00Z"}), "Out of usage, back Wed 1 Jul, 13:00");
assert.equal(t.agentReason("Chief inbox delivered but not progressed within the acknowledgement window", {until:"2026-11-18T02:12:31Z"}), "Not responding, retry Wed 18 Nov, 02:12");
assert(!t.agentReason("Waiting (J2829 probe)").includes("J2829"));

// Third-channel analytics never turn missing reads into zero progress.
{ // The goal is the first partner step and has no date (Ben, 26 Dec 2026).
  const card = t.fieldOrderCard({fieldOrder:{name:'Field Order History',targets:[],films:[]}});
  for (const words of ['pending / 500', 'pending / 3,000', 'no date set']) assert(card.includes(words), words);
  assert(!card.includes('2027-02-01'));
}
const fieldHtml=t.fieldOrderCard({fieldOrder:{through:'2026-11-17',targets:[{name:'Subscribers',current:50,target:1000,eta:null}],films:[{title:'<unsafe>',window:'48h',ctr:2,medianCtr:3,viewed:20,medianViewed:30,flags:['Tighten opening']} ]}});
assert(fieldHtml.includes('&lt;unsafe&gt;'));
assert(fieldHtml.includes('median 3'));
assert(fieldHtml.includes('not enough growth data'));
// Each figure says where it came from and when (Ben, 23 Nov: keep the monetisation card current).
const freshHtml=t.fieldOrderCard({fieldOrder:{through:'2026-11-21',targets:[{name:'Subscribers',current:1,target:1000,eta:null,source:'Studio',asOf:'2026-11-23T12:41:00Z'},{name:'Public watch hours (estimate)',current:0,target:4000,eta:null,source:'API estimate',asOf:'data through 2026-11-21'}],films:[]}});
assert(freshHtml.includes('<b>1 / 1,000</b> (Studio, 2026-11-23 12:41 UTC)'), freshHtml);
assert(freshHtml.includes('(API estimate, data through 2026-11-21)'), freshHtml);
assert(!fieldHtml.includes('(undefined'));

// Ben, 23 Nov 2026: a scheduled film back in production showed "Scheduled" with no progress, and queued work read as
// "In progress". Rework wins over Scheduled/Passed, queued is called queued, and relay rechecks are not a review.
{
  const sched={key:'WW2:002',type:'long',channel:'ww2',lane:'approved',youtube:{state:'scheduled',privacy:'private',publishAt:'2026-11-28T17:00:00Z',publishAtLondon:'Sat 28 Nov 2026 17:00 London'},
    jobs:[{id:'J3364',status:'open',kind:'assembly',progress:{step:1,of:4}},{id:'J3422',status:'blocked',kind:'vo',progress:{step:4,of:5}},{id:'J3417',status:'blocked',kind:'thumb'},{id:'J3428',status:'blocked',kind:'review',title:'Verify condition for J3422'}]};
  assert.strictEqual(t.videoLane(sched),'progress');
  assert(t.stage(sched).startsWith('Being reworked before launch (scheduled Sat 28 Nov 2026 17:00 London)'), t.stage(sched));
  const rowHtml=t.videoProductionRow(sched,Date.now(),{});
  assert(rowHtml.includes('Picture and edit: step 1 of 4 · paused, waiting for an agent to pick it back up'), rowHtml);
  assert(rowHtml.includes('Voice-over: step 4 of 5 · waiting for a step'), rowHtml);
  assert(!rowHtml.includes('UAT handoff complete') && !rowHtml.includes('outlook-line'), rowHtml);
  // Only a launch-day job left: back to Scheduled.
  const launchOnly={...sched,jobs:[sched.jobs[2]]};
  assert.strictEqual(t.videoLane(launchOnly),'scheduled');
  // Open jobs nobody has claimed are queued, not in progress.
  const queued={key:'WW2:004',type:'long',channel:'ww2',lane:'progress',jobs:[{id:'J3429',status:'open',kind:'image'}]};
  assert.strictEqual(t.stage(queued),'Queued · no agent on it yet');
  assert(t.videoProductionRow(queued,Date.now(),{}).includes('Archive photos · queued, no agent on it yet'));
  // A relay "Verify condition for" job does not put a film in QA.
  const recheck={key:'WW2:003',type:'long',channel:'ww2',lane:'progress',jobs:[{id:'J3205',status:'blocked',kind:'assembly'},{id:'J3392',status:'blocked',kind:'review',title:'Verify condition for J3205'}]};
  assert.strictEqual(t.isQa(recheck),false);
  assert.strictEqual(t.videoLane(recheck),'progress');
  assert.strictEqual(t.stage(recheck),'Waiting');
}

// Ben, 23 Nov 2026: "with any job still in progress, I can't see the list of outstanding tasks that are left".
{
  const planned={id:'J9001',status:'open',kind:'assembly',title:'Pilot 2 picture rebuild',remaining_action:'Repair the repeated photos, then re-run the gates',
    progress:{step:1,of:4,plan:['Check the ruling','Repair 13 repeated photos','Splice the new opening','Final gates and watch card']}};
  const page=t.jobPage({owb:{jobs:[planned]},tracker:{videos:[]}},'J9001',Date.now());
  assert(page.includes('✓ Check the ruling') && page.includes('○ Repair 13 repeated photos') && page.includes('(next)'), page);
  assert(page.includes('Step 1 of 4 done · paused, waiting for an agent to pick it back up'), page);
  const row=t.videoProductionRow({key:'WW2:002',type:'long',channel:'ww2',lane:'approved',youtube:{state:'scheduled',privacy:'private',publishAt:'2026-11-28T17:00:00Z'},jobs:[planned]},Date.now(),{});
  assert(row.includes('Picture and edit: step 1 of 4 · paused, waiting for an agent to pick it back up · next: Repair 13 repeated photos'), row);
  assert(t.jobCard({...planned,status:'claimed',by:'codex'}).includes('plan-steps'));
}

// Ben, 24 Nov 2026: the Schedule tab opens with the plan, per channel, from each channel's own publishing slots.
{
  const chans=[{slug:'owb',label:'OWB',name:'Orbit With Ben',cadence:{long:['Sun 18:00','Wed 18:00'],short:['Mon 11:30','Wed 11:30','Fri 11:30','Sat 11:30']}},
    {slug:'hos',label:'HOS',name:'History of Science',cadence:{long:['Thu 18:00'],short:['Sat 11:30','Fri 11:30','Sun 11:30','Tue 11:30']}},
    {slug:'ww2',label:'WW2',name:'Field Order History',cadence:{long:['Tue 17:00','Thu 17:00','Sat 17:00'],short:[]}}];
  const plan=t.planOverview({channels:chans});
  assert(plan.includes('The plan'), plan);
  assert(plan.includes('<b>2 long films</b> a week (Wed, Sun 18:00)') && plan.includes('<b>4 Shorts</b> (Mon, Wed, Fri, Sat 11:30)'), plan);
  assert(plan.includes('<b>1 long film</b> a week (Thu 18:00)') && plan.includes('(Tue, Fri, Sat, Sun 11:30)'), plan);
  assert(plan.includes('<b>3 long films</b> a week (Tue, Thu, Sat 17:00) · no Shorts'), plan);
  assert(plan.includes('The plan: 6 long films and 8 Shorts a week') && plan.includes('<details'), 'the weekly plan folds behind its total (Ben, 30 Nov: very busy)');
  assert.strictEqual(t.planOverview({channels:[]}), '');
  const tab=t.renderView({tracker:{videos:[]},owb:{jobs:[]},channels:chans},'schedule',Date.now(),{});
  assert(tab.indexOf('The plan') > tab.indexOf('<h1>Schedule</h1>'), 'plan sits on the Schedule tab');
}

// J3292: urgent red banner sits at the top of every page and hides cleanly when empty.
{
  const alertBoard = {
    ...board,
    alerts: {
      active: [{
        id: 'pull:OWB:gc1:2026-11-21T11:30',
        kind: 'pulled',
        message: 'Muons Short pulled (<music>). Needs your watch by 10:45 to keep today\'s 11:30 slot',
        href: '#review',
      }],
    },
  };
  for (const tab of ['overview', 'videos', 'review', 'agents', 'schedule']) {
    const out = t.renderView(alertBoard, tab, NOW);
    assert(out.startsWith('<div class="urgent-banner" role="alert"'), `${tab} leads with red urgent banner`);
    assert(out.includes('Muons Short pulled (&lt;music&gt;)'), `${tab} escapes banner text`);
    assert(out.includes('href="#review"'), `${tab} links to watch card`);
  }
  for (const opts of [{uatKey: 'OWB:019'}, {videoKey: 'OWB:019'}, {hash: '#plan'}, {hash: '#firstday'}, {hash: '#channels'}]) {
    const out = t.renderView(alertBoard, 'overview', NOW, opts);
    assert(out.startsWith('<div class="urgent-banner" role="alert"'), `subpage ${JSON.stringify(opts)} leads with red urgent banner`);
  }
  const quietBoard = {...board, alerts: {active: []}};
  assert.equal(t.urgentBannerHtml(quietBoard), '', 'no banner when alerts are empty');
  assert(!t.renderView(quietBoard, 'overview', NOW).includes('urgent-banner'), 'overview clean with no active alerts');
  console.log('Urgent alert banner OK');
}

// J3357: the Agents tab carries the relay's idle alarm and retained hard pins.
{
  const alarmBoard = {...board, machines: {machines: [{id: 'mini',
    idleAlarm: {message: 'Mini idle for 30 minutes: J3357 <waiting>'},
    hardPins: ['J3358 pinned to codex (hard pin retained)']}]}};
  const html = t.agents(alarmBoard, NOW);
  assert(html.includes('role="alert">Mini idle for 30 minutes: J3357 &lt;waiting&gt;'));
  assert(html.includes('J3358 pinned to codex (hard pin retained)'));
  assert(!t.agents({...board, machines: {machines: []}}, NOW).includes('Mini idle for 30 minutes'));
  console.log('Relay idle alarm on Agents OK');
}

// 24 Nov 2026 (Ben: why jobs are missed and build up in the past): the Overview's Stuck panel.
{
  const at = Date.parse('2026-11-24T12:00:00Z');
  const sb = {
    models: {models: [
      {id: 'cursor', name: 'Cursor', status: 'red', why: 'Weekly usage limit reached. It resets in 2 days.', until: '2026-11-26T11:00Z'},
      {id: 'codex', name: 'Codex', status: 'green', why: 'ready'},
      {id: 'elevenlabs', name: 'ElevenLabs', status: 'red', why: 'not tracked'}]},
    owb: {jobs: [
      {id: 'J1', status: 'open', title: 'Upload the Titan Short', plain: 'Uploading the Titan Short', due: '2026-11-24T09:00:00Z', created_at: '2026-11-24T08:00Z'},
      {id: 'J2', status: 'blocked', title: 'Old held job', created_at: '2026-10-25T08:00Z'},
      {id: 'J3', status: 'blocked', title: 'Fresh held job', created_at: '2026-11-23T08:00Z'},
      {id: 'J4', status: 'open', title: 'Verify condition for J2', recheck_of: 'J2', due: '2026-11-20T09:00:00Z'},
      {id: 'J5', status: 'done', title: 'Finished', due: '2026-11-20T09:00:00Z'},
      {id: 'J6', status: 'open', title: 'Future', due: '2026-11-30T09:00:00Z'},
      {id: 'J7', status: 'blocked', title: 'Pin once public', created_at: '2026-10-25T08:00Z', hold: {type: 'public', check_at: '2026-12-06T18:05:00Z'}}]},
  };
  const m = t.stuckModel(sb, at);
  assert.deepStrictEqual(m.out.map(a => a.name), ['Cursor'], 'only real agents that are out (not tool pools)');
  assert.strictEqual(m.out[0].back, Date.parse('2026-11-26T11:00Z'));
  assert.deepStrictEqual(m.overdue.map(j => j.id), ['J1'], 'overdue live jobs only, condition checks left out');
  assert.deepStrictEqual(m.stale.map(j => j.id), ['J2'], 'blocked more than three days; a dated wait (J7) is on schedule, not stuck');
  const html = t.stuckSection(sb, at);
  assert(html.includes('<b>Stuck</b>') && html.includes('1 late') && html.includes('1 waiting 3+ days') && html.includes('1 agent out'));
  assert(html.includes('Uploading the Titan Short') && html.includes('3 h late'), 'plain job line with how late');
  assert(html.includes('back Thu 26 Nov'), 'says when the agent is back');
  assert(html.includes('href="#job=J2"'), 'each line opens its job');
  assert.strictEqual(t.stuckSection({models: {models: []}, owb: {jobs: []}}, at), '', 'nothing stuck: no panel');
  const full = {...board, models: sb.models, owb: {...(board.owb || {}), jobs: [...((board.owb || {}).jobs || []), ...sb.owb.jobs]}};
  assert(t.renderView(full, 'overview', at).includes('overview-stuck'), 'Overview shows the panel');
  // J4109: blocked on Ben with nothing left for him to answer (J3853 sat two days after his OK).
  const sb2 = {models: {models: []}, owb: {jobs: [
    {id: 'J3853', status: 'blocked', title: 'Next Short cut', created_at: '2026-11-24T08:00Z', hold: {type: 'ben', condition: 'Waiting for Ben\'s watch'}, awaits_was: {what: 'watch v02'}},
    {id: 'J3854', status: 'blocked', title: 'Still asking', created_at: '2026-11-24T08:00Z', hold: {type: 'ben', condition: 'watch'}, awaits_ben: {what: 'watch v03'}},
    {id: 'J3855', status: 'blocked', title: 'His sign-in', created_at: '2026-11-24T08:00Z', hold: {type: 'ben', condition: 'Ben signs in to Studio'}}]}};
  const m2 = t.stuckModel(sb2, at);
  assert.deepStrictEqual(m2.answered.map(j => j.id), ['J3853'], 'only a ben hold with nothing left to answer');
  const html2 = t.stuckSection(sb2, at);
  assert(html2.includes('1 answered by Ben, still held') && html2.includes('href="#job=J3853"'));
  console.log('Stuck panel OK');
}

// J3650: Market intelligence tab renders breakouts, escapes text, supports niche/format filters, and shows weekly patterns.
{
  const mktBoard = {
    ...board,
    market: {
      schemaVersion: 1,
      updatedAt: '2026-11-25T06:40:00Z',
      watchlistTotal: 90,
      farmFilteredCount: 4,
      patterns: {
        count: 2,
        avg_word_count: 8.5,
        pct_searched_name: 50.0,
        pct_how_why: 50.0,
        pct_has_number: 50.0,
        title_openers: [{key: 'searched_name', label: 'Searched subject first', count: 1, pct: 50.0}],
        thumbnail_traits: [{label: 'Bright grade', count: 1, pct: 50.0}],
      },
      breakouts: [
        {
          videoId: 'vidWW2', niche: 'ww2', format: 'long',
          title: 'Pearl Harbor Salvage <script>: How 21 Winches Raised a Battleship',
          thumbnail: 'https://i.ytimg.com/vi/vidWW2/hqdefault.jpg',
          channel: 'Rising Eng', subscribers: 1410, tier: 'rising',
          ageHours: 36, views: 522000, viewsPerHour: 14500, multiple: 530.0,
          angle: 'Field Order long: archive-photo salvage breakdown.',
          thumbTags: {grade: 'bright', fillPct: 68.5},
        },
        {
          videoId: 'vidOWB', niche: 'owb', format: 'short',
          title: 'Why Is Europa Ice Cracked?',
          thumbnail: 'https://i.ytimg.com/vi/vidOWB/hqdefault.jpg',
          channel: 'Space Lab', subscribers: 85000, tier: 'benchmark',
          ageHours: 24, views: 95000, viewsPerHour: 3958, multiple: 4.2,
          angle: 'Orbit Short: 22-27s wonder-led question on Europa.',
          thumbTags: {grade: 'normal', fillPct: 54.0},
        },
      ],
    },
  };
  t.setMarketFilter('all', 'all');
  const html = t.renderView(mktBoard, 'market', NOW);
  assert(html.includes('<h1>Market</h1>'), 'Market heading renders');
  assert(html.includes('90 channels tracked') && html.includes('4 farms filtered'), 'Market metadata renders');
  assert(html.includes('Patterns this week') && html.includes('Searched subject first'), 'Patterns summary renders');
  assert(html.includes('Pearl Harbor Salvage &lt;script&gt;') && !html.includes('<script>'), 'Market escapes titles');
  assert(html.includes('530.0× median') && html.includes('14.5k/hr') && html.includes('1.4k subs'), 'Breakout metrics render');
  assert(html.includes('Angle we could take:') && html.includes('Field Order long:'), 'Angle line renders');
  assert(html.includes('vidWW2/hqdefault.jpg') && html.includes('Rising'), 'Thumbnail and rising tag render');

  t.setMarketFilter('owb', 'short');
  const filtered = t.renderTab('market', mktBoard, NOW);
  assert(filtered.includes('Why Is Europa Ice Cracked?') && !filtered.includes('Pearl Harbor Salvage'), 'Niche + format filters narrow breakouts');

  t.setMarketFilter('hos', 'all');
  const emptyFiltered = t.renderTab('market', mktBoard, NOW);
  assert(emptyFiltered.includes('No breakouts match the current filter'), 'Empty filter state renders cleanly');

  t.setMarketFilter('all', 'all');
  const pending = t.renderTab('market', {...board, market: {breakouts: [], note: 'Pending first sweep'}}, NOW);
  assert(pending.includes('Pending first sweep'), 'Pending empty market state renders cleanly');
  console.log('Market tab OK');
}

assert(t.activityCard({owb:{jobs:[],idleReason:"Idle: 3 waiting on a Chief review (oldest 1 h 20 m)"}},NOW).includes("Idle: 3 waiting on a Chief review"));

// Score tab (Ben, 30 Nov 2026): the score sits beside the 48-hour result and every value is escaped.
{
  const sb = {scorecard: {items: [
    {id: 'WW2:001', channel: 'ww2', channelName: 'Field Order History', film: '001', title: 'Mulberry <b>', stage: 'out', aired: true,
     air: '2026-11-22', searchMonthly: 20377, competition: 45, busyPerDay: 3, bigChannel: false, points: {search: 2, competition: 2, busy: 2},
     total: 6, verdict: 'pass', expect: '1,000+ impressions in 48 h', outcome: {impressions48h: 1561, ctr48h: 0.9}, result: 'strong', prediction: 'as predicted'},
    {id: 'WW2:015', channel: 'ww2', channelName: 'Field Order History', film: '015', title: 'Higgins Boat', stage: 'upcoming', aired: false,
     air: '2026-12-29', searchMonthly: null, belowFloor: true, competition: 40, busyPerDay: 2.3, bigChannel: true, points: {search: 0, competition: 2, busy: 0},
     total: 2, verdict: 'fail', expect: 'under 300 impressions in 48 h', outcome: {}, result: null, prediction: null},
    {id: 'HOS:x', channel: 'hos', channelName: 'History of Science', film: '', title: 'Idea', stage: 'idea', aired: false, air: '',
     points: {search: null, competition: 2, busy: 2}, total: null, verdict: 'unscored', outcome: {}}],
    calibration: {n: 1, asPredicted: 1, byVerdict: {pass: {n: 1, medianImpressions48h: 1561}, amber: {n: 0}, fail: {n: 0}}, note: 'Too few launches'}}};
  t.setScoreCh('all'); t.setScoreView('upcoming');
  const html = t.scoreTab(sb);
  assert(html.includes('under 750') && html.includes('big channel'), 'unmeasured search and a big channel are named');
  assert(!html.includes('Mulberry'), 'Coming up leaves aired films out');
  assert(html.includes('data-sw="out"') && html.includes('Already out 1') && html.includes('Fixable (amber) 1'), 'view chips carry counts');
  t.setScoreView('out');
  const outHtml = t.scoreTab(sb);
  assert(outHtml.includes('Mulberry &lt;b&gt;') && !outHtml.includes('Mulberry <b>'), 'Score tab escapes titles');
  assert(outHtml.includes('1.6k') && outHtml.includes('As predicted'), 'an aired video shows its 48-hour result and the call');
  assert(outHtml.includes('Called right: <b>1 of 1</b>'), 'calibration sits with the aired films');
  t.setScoreView('fixable');
  assert(t.scoreTab(sb).includes('Idea') && t.scoreTab(sb).includes('not scored yet'), 'an unscored idea is fixable and says so');
  t.setScoreView('upcoming');
  sb.scorecard.items[1].audience = 'other'; sb.scorecard.items[1].markets = ['DE', 'IN'];
  assert(t.scoreTab(sb).includes('not English (DE, IN)'), 'a non-English audience is named on the card');
  sb.scorecard.items[1].audience = 'unknown';
  t.setScoreCh('hos');
  assert(!t.scoreTab(sb).includes('Higgins Boat'), 'the channel filter hides other channels');
  t.setScoreCh('all');
  assert(t.scoreTab({}).includes('No scores recorded yet'), 'an empty board says so');
  assert(t.renderTab('score', Object.assign({}, board, sb), NOW).includes('Score'), 'renderTab routes the Score tab');
  sb.scorecard.published = [
    {channel: 'ww2', channelName: 'Field Order History', videoId: 'v1', title: 'Pub <i>', publishedAt: '2026-11-22', views48h: 32, impressions48h: 1561, ctr48h: 0.9, total: 6, verdict: 'pass'},
    {channel: 'hos', channelName: 'History of Science', videoId: 'v2', title: 'Old long', publishedAt: '2026-10-01', views: 21, views7d: 6}];
  t.setScoreView('out');
  const ph = t.scoreTab(sb);
  assert(ph.includes('Every published long with its numbers') && ph.includes('Pub &lt;i&gt;') && !ph.includes('Pub <i>'), 'published longs are listed and escaped');
  assert(ph.includes('Score 6/6') && ph.includes('Not scored yet') && ph.includes('in first 7 days'), 'each published long shows its score or that it has none, and its numbers');
  sb.scorecard.published.push({channel: 'ww2', channelName: 'Field Order History', videoId: 'v3', title: 'B-29', publishedAt: '2026-11-28', pending: '48-hour read due Mon 30 Nov', total: 4, verdict: 'fail'});
  assert(t.scoreTab(sb).includes('48-hour read due Mon 30 Nov'), 'a live video waiting for its read says when it is due');
  t.setScoreCh('hos');
  assert(!t.scoreTab(sb).includes('Pub &lt;i&gt;'), 'the channel filter applies to published longs');
  t.setScoreCh('all'); t.setScoreView('upcoming');
}
console.log('score tab ok');

// Simpler board (Ben, 30 Nov 2026: "very busy"): Topics holds Score and Market; totals and monetisation leave Home.
{
  const tb = {tracker: {videos: []}, scorecard: {items: []}, market: {breakouts: []},
    progress24h: {hours: 24, films: [], videoJobs: 3, jobsDone: 5, milestones: 1, moved: []},
    fieldOrder: {name: 'Field Order History', targets: [], films: []}};
  const topics = t.renderTab('topics', tb, NOW);
  assert(topics.includes('data-tv="score"') && topics.includes('data-tv="market"') && topics.includes('<h1>Score</h1>'), 'Topics opens on Score with a Market switch');
  const home = t.overview(tb, NOW);
  assert(!home.includes('overview-p24-stats') && !home.includes('pending / 500'), 'Home drops Studio totals and the monetisation card');
  assert(t.renderTab('agents', tb, NOW).includes('overview-p24-stats'), 'Studio totals sit on Agents');
  assert(t.channelsPage(tb).includes('pending / 500'), 'the monetisation card sits on Channels');
}
console.log('simpler board ok');

// Score views (Ben, 3 Dec: "I want to see the next video to go live ... and the ones after that, and the dates";
// past films apart; amber fixable, fail shelved; "when this was last checked ... Is it still valid today?").
{
  const mk = (id, ch, air, total, verdict, stage, extra) => Object.assign({id, channel: ch, channelName: ch, film: id, title: 'Film ' + id,
    stage, aired: stage === 'out' || stage === 'history', air, points: {search: 2, competition: 2, busy: 2}, total, verdict, outcome: {}}, extra || {});
  const vb = {scorecard: {items: [
    mk('009', 'ww2', '2026-12-12', 4, 'fail', 'upcoming', {checkedAt: '2026-11-20', checkDue: 'Re-check due: last checked 13 days ago', points: {search: 2, competition: 0, busy: 2}}),
    mk('015', 'ww2', '2026-12-08', 6, 'pass', 'upcoming', {checkedAt: '2026-12-03'}),
    mk('006', 'ww2', '2026-12-05', 6, 'pass', 'upcoming', {checkedAt: '2026-12-02'}),
    mk('001', 'ww2', '2026-11-22', 6, 'pass', 'out'),
    mk('003', 'ww2', '2026-11-28', 4, 'fail', 'out'),
    mk('018', 'ww2', '', 6, 'pass', 'idea', {checkedAt: '2026-12-01'}),
    mk('013', 'ww2', '', 5, 'amber', 'idea', {checkedAt: '2026-12-01', points: {search: 2, competition: 1, busy: 2}}),
    mk('016', 'ww2', '', 2, 'fail', 'held', {points: {search: 2, competition: 0, busy: 0}, bigChannel: true}),
    mk('029', 'owb', '2026-12-06', 4, 'fail', 'upcoming', {checkedAt: '2026-12-03'})],
    published: [{title: 'Pub one', channel: 'ww2', verdict: 'pass', total: 6}], calibration: {n: 0}}};
  const NOW3 = '2026-12-03T10:00:00Z';
  t.setScoreCh('ww2'); t.setScoreView('upcoming');
  const up = t.scoreTab(vb, NOW3);
  const at = (h, f) => h.indexOf('Film ' + f);
  assert(at(up, '006') > -1 && at(up, '006') < at(up, '015') && at(up, '015') < at(up, '009'), 'Coming up: next film first, then by date');
  assert((up.match(/Next · /g) || []).length === 1 && /Next · Airs 5 Dec/.test(up), 'only the next film is marked Next');
  assert(at(up, '001') === -1 && at(up, '018') === -1 && at(up, '016') === -1, 'aired, idea and shelved films stay off Coming up');
  assert(up.includes('Dated, but the topic is below the mark') && up.includes('Topic below the mark (needs 5/6)'), 'a dated FOH film under 5/6 sits under review');
  const five = t.scoreTab({scorecard: {items: [mk('021', 'ww2', '2026-12-29', 5, 'amber', 'upcoming')], published: [], calibration: {n: 0}}}, NOW3);
  assert(five.includes('Coming up 1') && !five.includes('below the mark'), 'a dated FOH film at 5/6 goes out (Ben, 21 Dec)');
  assert(up.indexOf('Dated, but the topic') > at(up, '015') && up.indexOf('Dated, but the topic') < at(up, '009'), 'films going out come first; under review below');
  assert(up.includes('Coming up 2'), 'Coming up counts only films going out');
  assert(up.includes('Score checked 3 Dec (today)') && up.includes('Still valid'), 'each card says when its score was checked');
  assert(up.includes('Re-check due: last checked 13 days ago'), 'a stale score says it needs a re-check');
  assert(up.includes('too many rival videos'), 'a failing dated film says why');
  t.setScoreView('ready');
  const rd = t.scoreTab(vb, NOW3);
  assert(at(rd, '018') > -1 && at(rd, '013') === -1, 'Ready for a slot holds the 6/6 topics with no date');
  t.setScoreView('fixable');
  const fx = t.scoreTab(vb, NOW3);
  assert(at(fx, '013') > -1 && fx.includes('To fix:') && fx.includes('narrower angle'), 'Fixable shows amber topics with their fix');
  t.setScoreView('shelved');
  const sh = t.scoreTab(vb, NOW3);
  assert(at(sh, '016') > -1 && sh.includes('Why:') && sh.includes('100k+ channel'), 'Shelved shows failed topics and why');
  t.setScoreView('out');
  const ot = t.scoreTab(vb, NOW3);
  assert(at(ot, '003') > -1 && at(ot, '003') < at(ot, '001') && at(ot, '015') === -1, 'Already out: aired films, newest first');
  assert(ot.includes('Every published long with its numbers') && ot.includes('Is the score working?'), 'aired view keeps the reference list and the score check');
  // J6715: the panel counts both sides, says too few under 5, and the 28-day lines sit behind a tap.
  const side = (n, r14, r28) => ({ day14: { n, reached: { 200: r14 } }, day28: { n, reached: { 100: r28, 443: 0, 1000: 0 } } });
  const wk = t.scoreTab({ ...vb, scorecard: { ...vb.scorecard, working: { tooFew: 5, passed: side(6, 4, 5), notPassed: side(2, 0, 1) } } }, NOW3);
  assert(wk.includes('200 views in 14 days: passed <b>4 of 6</b>, not passed <b>0 of 2</b>') && wk.includes('too few films to say'), 'score-working panel shows both sides with film counts');
  assert(/<details[^>]*working-28[\s\S]*1,000 views/.test(wk), '28-day lines sit behind a tap');
  assert(!ot.includes('Score checked'), 'aired films do not show a freshness line');
  t.setScoreCh('owb'); t.setScoreView('upcoming');
  const ob = t.scoreTab(vb, NOW3);
  assert(at(ob, '029') > -1 && !ob.includes('Under review'), 'Orbit keeps a finished film at 4/6');
  t.setScoreCh('all'); t.setScoreView('upcoming');
}
console.log('score views ok');

// Monthly scorecard: comparison, unknown reasons, test windows, escaping, read-only UI.
{
  const m = value => ({value, reason: value == null ? "Missing boundary" : ""});
  const sc = {monthlyScorecard: {month:"2026-12",previousMonth:"2026-11",nextReview:"2027-01-04",note:"Recommendations only",channels:[{
    name:"Orbit <script>",current:{returnPerFilm:m(3),longHours:m(null)},previous:{returnPerFilm:m(2)},
    channelVerdict:"Tests come first; keep schedule",shortsVerdict:"Keep schedule while tests read",
    tests:[{film:"Journey <img>",day:3,days:14,views:null,keep:500,drop:200,finishes:"2026-12-22T18:00Z"}]
  }]}};
  const compact=t.scorecardSection(sc), full=t.scorecardSection(sc,true);
  assert(compact.includes('Monthly figures and coverage'));
  assert(full.includes('Missing boundary') && full.includes('2026-11') && full.includes('2026-12'));
  assert(full.includes('day 3 of 14') && full.includes('U: views not linked yet'));
  assert(full.includes('Journey &lt;img&gt;') && !full.includes('Journey <img>'));
  assert(full.includes('Orbit &lt;script&gt;'));
  assert(!full.includes('<button') && !full.includes('<input'));
  const home=t.overview(sc,NOW);
  assert(home.indexOf('Monthly channel scorecard') < home.indexOf('overview-channels'));
  assert(t.channelsPage(sc).includes('Monthly channel scorecard'));
  assert.equal(t.scorecardSection({}), '');
}

// Old job links keep their closed state when the record is archived (J6694, after J6692 O1). The fixture is the
// real snapshot output: kanban_snapshot.job_state_records carries no result, and completed_jobs (q.done) supplies a
// recent one; an old archived job outside q.done shows its state and name but no result.
{
  const {execFileSync} = require('child_process');
  const gen = String.raw`
import json, sys
from datetime import datetime, timezone
sys.path.insert(0, sys.argv[1])
import kanban_snapshot as k
at = datetime(2026, 10, 28, 20, tzinfo=timezone.utc)
def job(i, status, when, result=''):
    return {'id': i, 'title': 'Title ' + i, 'plain': 'Plain ' + i, 'status': status, 'by': 'codex', 'needs': 'any',
            'result': result, 'history': [{'at': when, 'by': 'codex', 'what': status + (': ' + result if result else '')}]}
jobs = [job('J0001', 'done', '2026-09-01T10:00Z', 'Archived old result'),
        job('J0002', 'done', '2026-10-28T19:00Z', 'Delivered the finished cut'),
        job('J0003', 'cancelled', '2026-09-02T10:00Z')]
jobs += [job('J%04d' % n, 'done', '2026-10-28T18:%02dZ' % (n - 100), 'filler') for n in range(100, 160)]
print(json.dumps({'jobStates': k.job_state_records(jobs), 'done': k.completed_jobs(jobs, at)}))`;
  const real = JSON.parse(execFileSync('python3', ['-c', gen, __dirname], {encoding: 'utf8'}));
  assert(Object.values(real.jobStates).every(s => !('result' in s)), 'jobStates carries no result');
  assert(real.done.some(x => x.id === 'J0002') && !real.done.some(x => x.id === 'J0001'), 'only the recent result is in q.done');
  const b = {owb: {jobs: [], jobStates: real.jobStates, done: real.done}, tracker: {videos: []}};
  const recent = t.jobPage(b, 'J0002', NOW);
  assert(recent.includes('Plain J0002') && recent.includes('Finished') && recent.includes('Delivered the finished cut'));
  assert(!recent.includes('In the queue'));
  const old = t.jobPage(b, 'J0001', NOW);
  assert(old.includes('Plain J0001') && old.includes('Finished') && old.includes('Title J0001'));
  assert(!old.includes('Archived old result') && !old.includes('Result so far') && !old.includes('In the queue'));
  const gone = t.jobPage(b, 'J0003', NOW);
  assert(gone.includes('Plain J0003') && gone.includes('Cancelled') && !gone.includes('In the queue'));
}

// Two scores and a tidier Home (Ben, 22 Dec 2026).
{
  const NOWT = Date.parse('2026-12-22T18:00:00Z');
  const checks = pts => [['opening', 'Opening'], ['question', 'Question held']].map(([key, label], i) => ({key, label, points: pts[i], why: `why <${key}>`}));
  const mk = (id, over = {}) => ({id, channel: 'ww2', channelName: 'Field Order History', film: id.slice(4), title: `Film ${id}`, stage: 'upcoming', air: '2026-12-29', total: 6, verdict: 'pass', points: {}, laneChecks: [],
    firstScore: {total: 9, outOf: 10, passMark: 8, topicMark: 5, ready: true}, filmScore: {total: 7, outOf: 10, ready: false, passMark: 8, checks: checks([2, 1]), fixes: ['Cut the <middle>.'], packaging: {total: 3, fixes: ['New thumbnail.'], checks: []}, markedAt: '2026-12-22'}, ...over});
  const bd = items => ({tracker: {videos: []}, scorecard: {items, published: [], calibration: {n: 0}, filmScores: {channels: ['ww2', 'owb', 'hos'], records: [{name: 'Views in 7 days', mark: '445', film: 'Stuka'}]}},
    fieldOrder: {name: 'Field Order History', targets: [{name: 'Subscribers', current: 3, target: 1000, asOf: '2026-12-22T06:45Z'}, {name: 'Public watch hours (estimate)', current: 189, target: 4000}, {name: 'Public watch hours (estimate)', current: 189, target: 8000}]}});
  t.setScoreCh('all'); t.setScoreView('upcoming');
  const tab = t.scoreTab(bd([mk('WW2:001')]), NOWT);
  assert(tab.includes('1. Topic, title and thumbnail') && tab.includes('9/10') && tab.includes('2. The film') && tab.includes('7/10'), 'both scores are on the card');
  assert(tab.includes('Fix before it goes live') && tab.includes('New thumbnail. Cut the &lt;middle&gt;.'), 'an unreleased film names every fix, escaped');
  assert(tab.includes('why &lt;opening&gt;'), 'each mark says why, escaped');
  const opened = (ok, over = {}) => { const f = mk('WW2:009', over); f.filmScore.firstLook = {ok}; return t.scoreTab(bd([f]), NOWT); };
  assert(opened(true).includes('Shows its subject at once') && opened(false).includes('Subject comes too late') && opened(null).includes('Not checked yet'), 'the opening check is on the card');
  assert(!tab.includes('First seconds:'), 'an older board file without the check shows nothing');
  t.setScoreView('out');
  const aired = t.scoreTab(bd([mk('WW2:002', {stage: 'out', aired: true, air: '2026-12-15'})]), NOWT);
  assert(aired.includes('Below the mark') && !aired.includes('To fix:</b> New thumbnail'), 'an aired film shows its marks, not fixes');
  assert(aired.includes('Records to beat') && aired.includes('445'), 'the records to beat sit with the aired films');
  const watched = mk('WW2:010', {stage: 'out', aired: true, air: '2026-12-15'});
  watched.filmScore.viewers = {clicked: 1.8, homeStayed: null, at1: 72, at10: 49, small: ['at1']};
  const did = t.scoreTab(bd([watched]), NOWT);
  assert(did.includes('1.8% clicked when shown it · 72% still watching at 1 minute (small sample) · 49% at 10 minutes') && !did.includes('home-page views stayed'), 'what viewers did, with thin readings named and missing ones left out');
  assert(!aired.includes('What viewers did'), 'a film with no reading shows no line');
  watched.numbers = {watching: {views: 487, at: '2026-12-28', m1: 79, m10: 56, small: false, low: {at: 681, behind: 68}}};
  const held = t.scoreTab(bd([watched]), NOWT);
  assert(held.includes('79% still there at 1 minute · 56% at 10 minutes · weakest around 11:21, where 68 of 100 videos this long do better'), 'the morning curve says how the film holds people and where it sags');
  assert(held.includes('1.8% clicked when shown it') && !held.includes('72% still watching at 1 minute'), 'and it replaces the hand-read shares, not the click rate');
  watched.numbers.watching = {views: 40, m1: 62, m10: null, small: true, low: null};
  assert(t.scoreTab(bd([watched]), NOWT).includes('62% still there at 1 minute (small sample)'), 'a few viewers are called a small sample');
  t.setScoreView('upcoming');
  const wave = (w, o = {}) => { t.setScoreView('making'); const h = t.scoreTab(bd([mk('WW2:007', {stage: 'making', making: 2, air: '', wave: w, ...o}), mk('WW2:008', {stage: 'making', making: 1, air: ''})]), NOWT); t.setScoreView('upcoming'); return h; };
  const busyWave = wave({hits: 3, views: 991224, small: 3, days: 90, level: 'strong'});
  assert(busyWave.includes('3 popular videos') && busyWave.includes('3 from small channels') && busyWave.includes('Strong') && busyWave.includes('Being made, no date yet'), 'a film being made shows its recent hits and no date');
  const unread = wave(null, {verdict: 'unscored', total: null, busyRealPerDay: 0.1, busyPerDay: null, checkedAt: '2026-12-22', filmScore: null, firstScore: null});
  assert(unread.includes('0.1/day') && unread.includes('Searches not read yet') && !unread.includes('Still valid'), 'an unscored film shows its rivals and never says its score is still valid');
  assert(busyWave.indexOf('Film WW2:008') < busyWave.indexOf('Film WW2:007'), 'films being made are listed in order');
  assert(wave({hits: 0, views: 0, small: 0, days: 90, level: 'none'}).includes('no popular video on this subject') && !wave(null).includes('Recent hits'), 'no wave is said plainly, and a missing one is not shown');
  const opinion = m => { const f = mk('WW2:006'); f.filmScore.second = {mark: m, outOf: 10}; return t.scoreTab(bd([f]), NOWT); };
  assert(opinion(5).includes('Second opinion: 5/10') && opinion(5).includes('Trust the lower one'), 'a much lower second opinion is pointed out');
  assert(opinion(6).includes('Second opinion: 6/10') && !opinion(6).includes('Trust the lower one') && !tab.includes('Second opinion'), 'a close one is only shown, and none is invented');
  const weak = t.scoreTab(bd([mk('WW2:003', {total: 4, verdict: 'fail', firstScore: {total: 8, outOf: 10, passMark: 8, topicMark: 5, ready: false}})]), NOWT);
  assert(weak.includes('Topic below its mark') && !weak.includes('Strong</span>'), 'good packaging never hides a weak topic');
  const seven = t.scoreTab(bd([mk('OWB:003', {channel: 'owb', total: 5, firstScore: {total: 7, outOf: 10, passMark: 8, topicMark: 5, ready: false}})]), NOWT);
  assert(seven.includes('Title or thumbnail to fix'), 'under 8 with a good topic points at the title or thumbnail (Ben, 23 Dec)');
  const blank = t.scoreTab(bd([mk('OWB:004', {channel: 'owb', filmScore: null, firstScore: null})]), NOWT);
  assert(blank.includes('not marked yet'), 'an unmarked film on any channel says so');
  const calm = t.scoreTab(bd([mk('OWB:005', {channel: 'owb', filmScore: {calm: true}})]), NOWT);
  assert(calm.includes('It is meant to be slow'), 'a sleep film is not marked');
  const home = t.overview(bd([mk('WW2:001'), mk('WW2:006', {air: '2026-12-27', firstScore: {total: null, outOf: 10}})]), NOWT);
  assert(home.includes('3 of 1,000') && home.includes('189 of 4,000') && !home.includes('of 8,000'), "Home shows the main channel's two goals once each");
  assert(home.indexOf('Film WW2:006') < home.indexOf('Film WW2:001') && home.includes('Topic 9/10') && home.includes('Film 7/10') && home.includes('Topic ?/10'), 'Home lists the next films by date with both scores');
  assert(home.indexOf('aria-label="Next films"') < home.indexOf('data-disclosure="home-studio"'), 'what matters comes before the folds');
  assert(!/<details class="home-fold"[^>]* open/.test(home), 'the folds start closed');
  assert(t.overview({tracker: {videos: []}}, NOWT).includes('<h1>Studio</h1>'), 'Home still draws with none of this data');
  t.setScoreCh('all');
  console.log('two scores and tidy home ok');
}
const storageBoard=JSON.parse(JSON.stringify(readyBoard));
storageBoard.briefs={watchStorage:{held:true,message:'Storage hold: new copies paused <unsafe>'}};
assert(t.renderTab('review',storageBoard,NOW).includes('Storage hold: new copies paused &lt;unsafe&gt;'));
assert(t.uat(storageBoard,'watch-now').includes('Storage hold: new copies paused &lt;unsafe&gt;'));
assert(!t.uat(storageBoard,'watch-now').includes('usually within half an hour'));
console.log('storage hold is visible and escaped on review and player');
for (const [w, want] of [[{url:'https://youtu.be/abc',kind:'youtube',version:'v05',source:'YouTube (watch copy retired)'}, 'Open v05 in YouTube'],
                         [{url:'shareddocuments://x',kind:'files',version:'v05',source:'iCloud Drive (watch copy retired)'}, 'Open v05 in iCloud Drive'],
                         [{url:'',kind:'files',version:'v05',file:'/Volumes/data/x/033_X_v05.mp4',source:'NAS (watch copy retired)'}, '/Volumes/data/x/033_X_v05.mp4']]) {
  const rb=JSON.parse(JSON.stringify(readyBoard));
  rb.tracker.videos.find(x=>x.key==='watch-now').watch=w;
  const page=t.uat(rb,'watch-now');
  assert(page.includes(want) && page.includes('phone copy was retired'), 'retired card explains itself: '+w.source);
  assert(!page.includes('usually within half an hour'), 'a retired card never promises a phone copy');
}
console.log('retired watch copies link out with an accurate note');
