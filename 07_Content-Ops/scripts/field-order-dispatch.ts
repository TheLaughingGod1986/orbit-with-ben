#!/usr/bin/env tsx
/** Dispatch Studio-only reads through the existing unattended queue. Never changes YouTube. */
import fs from 'fs';
import os from 'os';
import path from 'path';
import { execFileSync } from 'child_process';
import type { Snapshot } from '../src/lib/analytics/channel-tracker';
import { channelRoot, ENGINE_ROOT, assertAnalyticsEngine } from './analytics-paths';

type ReadJob = { title:string; plain:string; body:string; due:string; kind?:string; needs?:string };
export function planReads(s:Snapshot, now:Date):ReadJob[] {
  const jobs:ReadJob[]=[];
  for(const v of s.videos.filter(v=>v.privacy==='public' && v.format==='long' && v.publishedAt)) {
    for(const [label,hours,days] of [['48h',48,2],['7d',168,7]] as const) {
      if(now.getTime()<Date.parse(v.publishedAt!)+hours*3600000)continue;
      const startDate=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Los_Angeles',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date(v.publishedAt!));
      const endDate=new Date(Date.parse(startDate)+86400000*(days-1)).toISOString().slice(0,10);
      jobs.push({title:`Field Order History analytics read ${v.id} ${label}`,due:new Date(Date.parse(v.publishedAt!)+hours*3600000).toISOString(),
        plain:`Read how ${v.title} performed in its first ${days===2?'two':'seven'} days`,
        body:`J3006 automatic read-only learning loop. Channel ${s.channelId}; video ${v.id}; ${label} read due after ${hours} elapsed hours. This is the first daily dispatch after the deadline, not a claim of an exact live 48-hour capture.\nRead this channel's own channels/ww2/studio/RULES.md and 00_Brand/PLAYBOOK.md. Use the configured Studio browser and reuse_page; verify CHANNEL_ID before reading. No saves, account switching, publishing, title or thumbnail changes, spend or sign-in.\nCollect impressions, CTR percent, new and returning viewers and Test & Compare status/variant watch-time shares. Analytics period must be ${startDate} through ${endDate}, inclusive (Pacific dates matching the API); wait for reporting lag rather than substituting lifetime. Keep API views, hours, average seconds/percentage, subscribers, sources and retention/checkpoints.\nImport a strict dated read using 07_Content-Ops/scripts/field-order-studio-import.ts, merging with earlier windows. For suppressed or unavailable fields, use null and a missing reason, never zero. Record the video/window as attempted. Do not persist raw browser responses, credentials or account identity. Commit generated analytics from a clean worktree and report collection evidence. READS.md and board.json rebuild automatically. If there are triggers, recommend thumbnail first, then title, or tightening the next opening; never change packaging in this read job.\n`});
      // Every read feeds the channel's rules (ww2-channel studio/RULES.md rule 12; Ben, 23 Nov 2026: "rules improving
      // every video, every time we learn new data ... almost like recursive self-improvement").
      jobs.push({title:`Field Order History rules review ${v.id} ${label}`,due:new Date(Date.parse(v.publishedAt!)+(hours+12)*3600000).toISOString(),
        kind:'review',needs:'any',plain:`Update the channel's rules from what ${v.title}'s first ${days===2?'two':'seven'} days taught us`,
        body:`Rules review after the ${label} read of ${v.id} (${v.title}). Read-only on YouTube, £0. If the ${label} read job ("Field Order History analytics read ${v.id} ${label}") has not imported its numbers yet, wait for it rather than guessing.\n1. Read ww2-channel studio/RULES.md and studio/LEARNINGS.md, then this film's ${label} numbers in channels/ww2/05_Analytics/READS.md and board.json (strangers only: suggested, browse and search; never our own checks), its retention curve and traffic sources, and any running Test & Compare.\n2. For every open prediction in LEARNINGS.md that this read can test, write the result: held, failed, or not yet testable, with the numbers.\n3. Change RULES.md where the data says so: sharpen a rule, add one, or delete one that did not help, always with the data beside it. A rule whose prediction has failed twice is rewritten or deleted. Keep RULES.md under one page; history belongs in LEARNINGS.md.\n4. Add one LEARNINGS.md line per change: date, film, data, change, and what the next film should show if the change is right.\n5. If nothing changes, say why in one LEARNINGS.md line; a read never passes silently.\nOne ww2-channel PR (the Chief merges), one line on the thread. Never change a live film's title, thumbnail or schedule in this job: propose it as a separate job.\n`});
    }
  }
  // One channel read per reporting week, including the first week before any film is public.
  const monday=new Date(now);monday.setUTCHours(0,0,0,0);monday.setUTCDate(monday.getUTCDate()-(monday.getUTCDay()+6)%7);
  jobs.push({title:`Field Order History channel audience read ${monday.toISOString().slice(0,10)}`,due:now.toISOString(),
    plain:'Read Field Order History’s audience and progress towards monetisation',
    body:`J3006 automatic weekly read. Read-only, £0; channel ${s.channelId}. Reuse its configured Studio tab and verify channel identity. Never switch accounts, save settings or start a sign-in. Read qualified public watch hours (trailing 365 days) from Earn and when viewers are on YouTube from Audience (weekday, hour, relative activity and displayed timezone). Record Test & Compare results on public films if present. Never invent numbers if hidden or unavailable.\nUse the strict dated importer 07_Content-Ops/scripts/field-order-studio-import.ts; eligibleWatchHours is separate from the API estimate. whenViewers must carry its timezone. Use missing reasons for unavailable channel fields. Merge without replacing previous video windows, commit generated analytics in a clean worktree and report evidence. No public changes.\n`});
  // Daily totals keep the board's monetisation card current: the API's watch hours lag a day or two (Ben, 23 Nov 2026).
  if(s.videos.some(v=>v.privacy==='public' && v.publishedAt && Date.parse(v.publishedAt)<=now.getTime())) {
    const day=now.toISOString().slice(0,10);
    jobs.push({title:`Field Order History channel totals read ${day}`,due:now.toISOString(),
      plain:'Read Field Order History’s subscribers and watch hours so the board stays current',
      body:`J3006 automatic daily read, about ten minutes. Read-only, £0; channel ${s.channelId}. Reuse its configured Studio tab and verify channel identity. Never switch accounts, save settings or start a sign-in. In Studio Analytics, Overview, period Lifetime, read the channel's total subscribers and total watch time in hours, exactly as Studio shows them. Never invent numbers; if one is hidden, use null and a missing reason.\nIn the same visit read every public video's own watch time and views (Ben, 28 Dec 2026: the reports show hours gained film by film, "for example, plus 0.02 hours"). Use scripts/film_hours_read.py if it is there. Otherwise open each video's own Analytics, period Since published, Shorts included, and take the exact figure the page loads (EXTERNAL_WATCH_TIME, in milliseconds) divided by 3,600,000, to four decimals; if only the rounded figure can be read, use that. The channel's Advanced mode Lifetime table stops about two days back: use it only for a film whose own page will not load, and then add through with the last day it covers. Open Analytics pages only; never open or play a video.\nImport it all with the strict dated importer 07_Content-Ops/scripts/field-order-studio-import.ts as channelTotals {subscribers, watchHours} and filmTotals {"<video id>": {watchHours, views, through only where it applies}}, with readAt the time you read them and videos {}. If a film's figure is hidden, use null. If the film table cannot be read, import channelTotals alone and say so. Commit the generated analytics, film_hours.json included, from a clean worktree and report the two numbers and how many films were read. No public changes.\n`});
  }
  return jobs;
}
export function dispatchReads(s:Snapshot, queueRepo:string, now=new Date(), run=(args:string[])=>execFileSync('python3',args,{cwd:queueRepo,stdio:'pipe',timeout:120000})) {
  if(!/^UC[\w-]{22}$/.test(s.channelId) || s.channel!=='ww2')throw Error('Invalid Field Order History snapshot');
  // Closed jobs older than 21 days move to jobs/archive/queue_YYYY-MM.json (queue_store.py); they still count (J6687 F3).
  const queue=()=>{
    const jobs=JSON.parse(fs.readFileSync(path.join(queueRepo,'jobs/queue.json'),'utf8')).jobs as {title:string}[];
    const dir=path.join(queueRepo,'jobs/archive');
    const files=fs.existsSync(dir)?fs.readdirSync(dir).filter(f=>/^queue_\d{4}-\d{2}\.json$/.test(f)).sort():[];
    return [...jobs,...files.flatMap(f=>JSON.parse(fs.readFileSync(path.join(dir,f),'utf8')).jobs as {title:string}[])];
  };
  const created:string[]=[];
  for(const job of planReads(s,now)) {
    // All statuses count: completed/suppressed reads must not regenerate every morning.
    if(queue().some(j=>j.title===job.title))continue;
    const dir=fs.mkdtempSync(path.join(os.tmpdir(),'field-order-read-'));
    try {
      const file=path.join(dir,'brief.md');fs.writeFileSync(file,job.body);
      run([path.join(queueRepo,'scripts/jobs.py'),'add','--needs',job.needs??'mini','--kind',job.kind??'studio','--repo','ww2','--title',job.title,'--plain',job.plain,'--action',job.plain,'--due',job.due,'--body-file',file,'--by','codex','--git']);
      created.push(job.title);
    } finally {fs.rmSync(dir,{recursive:true,force:true});}
  }
  return created;
}
/** The shared active engine owns queue writes; channel records never do. */
export function queueRoot(engine=ENGINE_ROOT, configured=process.env.FIELD_ORDER_QUEUE_REPO):string {
  const repo=configured ?? engine;
  if(!path.isAbsolute(repo))throw Error('Field Order queue checkout must be absolute');
  try {
    const identity=(root:string)=>JSON.parse(fs.readFileSync(path.join(root,'channels/channels.json'),'utf8')).studio.github;
    const expected=identity(engine);
    if(typeof expected!=='string' || !expected || identity(repo)!==expected ||
       !fs.statSync(path.join(repo,'scripts/jobs.py')).isFile() ||
       !Array.isArray(JSON.parse(fs.readFileSync(path.join(repo,'jobs/queue.json'),'utf8')).jobs)) {
      throw Error('wrong queue');
    }
  } catch {
    throw Error('Field Order queue checkout is missing or belongs to a different engine');
  }
  return path.resolve(repo);
}

export function latestSnapshot(dir=path.join(channelRoot('ww2'),'snapshots')):Snapshot {
  const files=fs.readdirSync(dir).filter(f=>/^\d{4}-\d{2}-\d{2}\.json$/.test(f)).sort();
  if(!files.length)throw Error('No Field Order History snapshot; no Studio jobs dispatched');
  return JSON.parse(fs.readFileSync(path.join(dir,files.at(-1)!), 'utf8')) as Snapshot;
}

if(require.main===module) {
  assertAnalyticsEngine();
  if(!process.env.YT_CHANNEL_ID_WW2 || !process.env.YT_ANALYTICS_REFRESH_TOKEN_WW2) {
    console.log('Field Order History Studio dispatch disabled until own read-only sign-in');
  } else {
    const s=latestSnapshot();
    if(s.channelId!==process.env.YT_CHANNEL_ID_WW2 || Date.now()-Date.parse(s.takenAt)>86400000)throw Error('Missing fresh own-channel snapshot; no Studio jobs dispatched');
    const repo=queueRoot();
    console.log(`Field Order History: ${dispatchReads(s,repo).length} Studio read jobs queued`);
  }
}
