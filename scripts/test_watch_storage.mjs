import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,rm,readFile} from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {inventory,admit,guardedUpload,LIMIT} from './watch_storage.mjs';
const cfg={accountId:'test',bucket:'bucket',accessKeyId:'key',secretAccessKey:'secret'};
const xml=(n,tail='')=>`<ListBucketResult><Contents><Key>social/a&amp;b.mp4</Key><Size>${n}</Size><LastModified>2026-12-22T00:00:00Z</LastModified></Contents><IsTruncated>${tail?'true':'false'}</IsTruncated>${tail}</ListBucketResult>`;
const response=body=>({ok:true,text:async()=>body});
test('whole bucket, projection and boundary',()=>{
 assert.equal(admit(LIMIT,1),false); assert.equal(admit(LIMIT-10,11),false);
 assert.equal(admit(LIMIT-10,10),true); assert.equal(admit(NaN,1),false);
});
test('pagination and decoded keys, includes social',async()=>{
 let calls=0; const f=async url=>{calls++; if(calls===2) assert.match(url,/continuation-token=next/); return response(calls===1?xml(30,'<NextContinuationToken>next</NextContinuationToken>'):xml(40));};
 const inv=await inventory(cfg,f); assert.equal(inv.bytes,70); assert.equal(inv.objects[0].key,'social/a&b.mp4');
});
test('malformed, truncated, failed reads fail closed',async()=>{
 for(const body of ['<Error>bad</Error>',xml('NaN'),xml(1,' '),xml(1).replace('<Size>1</Size>','')])
  await assert.rejects(inventory(cfg,async()=>response(body)));
 await assert.rejects(inventory(cfg,async()=>({ok:false})));
});
test('capacity failure and over limit never PUT, status visible',async()=>{
 const state=await mkdtemp(path.join(os.tmpdir(),'watch-storage-')); let puts=0;
 try {
  for(const f of [async()=>response(xml(LIMIT)),async()=>{throw Error('network');}])
   await assert.rejects(guardedUpload(cfg,1,async()=>puts++,{state,fetchImpl:f}));
  assert.equal(puts,0); assert.equal(JSON.parse(await readFile(path.join(state,'watch_storage.json'))).held,true);
 }finally{await rm(state,{recursive:true});}
});
test('concurrent writers cannot both admit; next read sees completed upload',async()=>{
 const state=await mkdtemp(path.join(os.tmpdir(),'watch-storage-')); let bytes=LIMIT-10,release,started;
 const ready=new Promise(r=>started=r); const wait=new Promise(r=>release=r); const f=async()=>response(xml(bytes));
 try {
  const first=guardedUpload(cfg,8,async()=>{started();await wait;bytes+=8;return 'ok';},{state,fetchImpl:f});
  await ready;
  await assert.rejects(guardedUpload(cfg,8,async()=>assert.fail('second PUT'),{state,fetchImpl:f}),/reserved/);
  release(); assert.equal(await first,'ok');
  await assert.rejects(guardedUpload(cfg,8,async()=>assert.fail('third PUT'),{state,fetchImpl:f}),/7 GB/);
 }finally{await rm(state,{recursive:true});}
});
import {writeFile} from 'node:fs/promises';
import {spawnSync} from 'node:child_process';
const uploader=new URL('./watch_upload.mjs',import.meta.url).href;
test('real uploader entry point: direct and phone-sized files denied before PUT; probe never PUTs',async()=>{
 const home=await mkdtemp(path.join(os.tmpdir(),'watch-entry-'));
 try {
  const file=path.join(home,'cut_PHONE.mp4');await writeFile(file,'fixture');
  for(const [bytes,probe,expected] of [[LIMIT,false,1],[LIMIT-1,false,1],[0,true,0],[0,false,0]]) {
   const js=`globalThis.fetch=async(url,opts)=>{if(opts?.method==='PUT'){console.error('FAKE_PUT');return {ok:true};}return {ok:true,text:async()=>${JSON.stringify(xml(bytes))}};};process.argv=['node','uploader','fixture-cut',${JSON.stringify(file)},${JSON.stringify(probe?'--check-only':'')}];await import(${JSON.stringify(uploader)});`;
   const res=spawnSync(process.execPath,['--input-type=module','-e',js],{encoding:'utf8',env:{...process.env,HOME:home,ORBIT_REPO:home,R2_ACCOUNT_ID:'dummy',R2_ACCESS_KEY_ID:'dummy',R2_SECRET_ACCESS_KEY:'dummy',R2_PUBLIC_URL:'https://dummy.invalid'}});
   assert.equal(res.status,expected,res.stderr);
   assert.equal(res.stderr.includes('FAKE_PUT'),bytes===0&&!probe);
  }
 }finally{await rm(home,{recursive:true});}
});
test('--bytes asks for the copy\'s room, only with --check-only',async()=>{
 const home=await mkdtemp(path.join(os.tmpdir(),'watch-bytes-'));
 try {
  const file=path.join(home,'film.mp4');await writeFile(file,'x'.repeat(2000));
  const used=LIMIT-1000;   // room for 1,000 bytes: the 2,000-byte film would not fit, its copy does
  for(const [args,expected] of [[['--check-only'],1],[['--check-only','--bytes=400'],0],[['--check-only','--bytes=1001'],1],[['--bytes=400'],1]]) {
   const js=`globalThis.fetch=async(url,opts)=>{if(opts?.method==='PUT'){console.error('FAKE_PUT');return {ok:true};}return {ok:true,text:async()=>${JSON.stringify(xml(used))}};};process.argv=['node','uploader','fixture-cut',${JSON.stringify(file)},...${JSON.stringify(args)}];await import(${JSON.stringify(uploader)});`;
   const res=spawnSync(process.execPath,['--input-type=module','-e',js],{encoding:'utf8',env:{...process.env,HOME:home,ORBIT_REPO:home,R2_ACCOUNT_ID:'dummy',R2_ACCESS_KEY_ID:'dummy',R2_SECRET_ACCESS_KEY:'dummy',R2_PUBLIC_URL:'https://dummy.invalid'}});
   assert.equal(res.status,expected,args.join(' ')+res.stderr);
   assert.equal(res.stderr.includes('FAKE_PUT'),false);
  }
 }finally{await rm(home,{recursive:true});}
});
