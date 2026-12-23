// Admission for Mini watch writers only. Existing playback and social writers are unchanged.
import { mkdir, readFile, rename, rmdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import os from 'node:os';
import { signedHeaders } from '../05_Analytics/kanban/board_site/r2sign.js';
export const LIMIT = 7_000_000_000;
export const STATE = path.join(os.homedir(), '.config', 'studio-kanban');
const decode = s => s.replace(/&#(x[0-9a-f]+|[0-9]+);/gi, (_, n) => String.fromCodePoint(n[0].toLowerCase()==='x' ? parseInt(n.slice(1),16) : +n))
  .replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&apos;/g,"'").replace(/&amp;/g,'&');
export async function inventory(cfg, fetchImpl = fetch) {
  const objects = [], seen = new Set();
  let token = '';
  do {
    const url = `https://${cfg.accountId}.r2.cloudflarestorage.com/${cfg.bucket}?list-type=2&max-keys=1000` + (token ? `&continuation-token=${encodeURIComponent(token)}` : '');
    const res = await fetchImpl(url, {headers:signedHeaders({method:'GET',url,...cfg}), signal:AbortSignal.timeout(30_000)});
    if (!res.ok) throw new Error('capacity read failed');
    const xml = await res.text();
    if (!/<ListBucketResult\b/.test(xml) || !/<\/ListBucketResult>/.test(xml) || !/<IsTruncated>(true|false)<\/IsTruncated>/.test(xml)) throw new Error('invalid capacity listing');
    const count = (xml.match(/<KeyCount>(\d+)<\/KeyCount>/) || [])[1];
    const matches = [...xml.matchAll(/<Contents>([\s\S]*?)<\/Contents>/g)];
    if ((count !== undefined && +count !== matches.length) || (xml.match(/<Contents\b/g)||[]).length !== matches.length) throw new Error('incomplete object metadata');
    for (const m of xml.matchAll(/<Contents>([\s\S]*?)<\/Contents>/g)) {
      const get = t => (m[1].match(new RegExp(`<${t}>([^<]*)</${t}>`)) || [])[1];
      const key = get('Key'), raw = get('Size'), mod = get('LastModified');
      if (!key || !/^\d+$/.test(raw || '') || !Number.isSafeInteger(+raw) || !Number.isFinite(Date.parse(mod))) throw new Error('invalid object metadata');
      objects.push({key:decode(key), size:+raw, mod});
    }
    token = /<IsTruncated>true<\/IsTruncated>/.test(xml) ? decode((xml.match(/<NextContinuationToken>([^<]+)<\/NextContinuationToken>/)||[])[1] || '') : '';
    if (/<IsTruncated>true<\/IsTruncated>/.test(xml) && (!token || seen.has(token))) throw new Error('incomplete capacity listing');
    seen.add(token);
  } while(token);
  const bytes = objects.reduce((n,x)=>n+x.size,0);
  if (!Number.isSafeInteger(bytes)) throw new Error('invalid capacity total');
  return {objects, bytes};
}
export function admit(bytes, projected) {
  return Number.isSafeInteger(bytes) && bytes >= 0 && Number.isSafeInteger(projected) && projected > 0 && bytes < LIMIT && bytes + projected <= LIMIT;
}
async function status(state, doc) {
  const file = path.join(state,'watch_storage.json'), tmp = `${file}.${process.pid}.tmp`;
  await writeFile(tmp, JSON.stringify({at:new Date().toISOString(),limit:LIMIT,...doc})+'\n', {mode:0o600});
  await rename(tmp,file);
}
export async function guardedUpload(cfg, projected, upload, {state=STATE, fetchImpl=fetch, probe=false}={}) {
  await mkdir(state,{recursive:true});
  const lock = path.join(state,'watch_storage.lock');
  try { await mkdir(lock); } catch(e) {
    if (e.code !== 'EEXIST') throw e;
    // Never remove another process's lock, including a crashed writer's uncertain reservation.
    await status(state,{held:true,message:'Storage hold: another watch upload is reserved. The agents will retry after it finishes.'});
    throw new Error('Storage hold: another watch upload is reserved; retry after it finishes.');
  }
  try {
    let inv;
    try { inv = await inventory(cfg,fetchImpl); } catch {
      await status(state,{held:true,message:'Storage hold: bucket capacity could not be verified. New watch copies are paused.'});
      throw new Error('Storage hold: bucket capacity could not be verified.');
    }
    if (!admit(inv.bytes,projected)) {
      await status(state,{held:true,bytes:inv.bytes,projected,message:'Storage hold: new watch copies are paused at the 7 GB storage limit. Existing videos still play.'});
      throw new Error('Storage hold: whole bucket plus proposed watch copy exceeds the 7 GB limit.');
    }
    // Keep the shared lock through PUT: the next admission reads this completed upload too.
    const result = probe ? null : await upload();
    await status(state,{held:false,bytes:inv.bytes+(probe ? 0 : projected),projected:0,message:''});
    return result;
  } finally { await rmdir(lock); }
}
