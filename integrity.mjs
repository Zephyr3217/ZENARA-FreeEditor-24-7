// ZENARA FreeEditor 24/7. This module is pinned by each official command before import.
// Only the signed public release receipt is fetched, never code or an editor file.
import {readFileSync,lstatSync,readdirSync,mkdirSync,writeFileSync} from 'node:fs';
import {createHash,verify} from 'node:crypto';
import {join,resolve} from 'node:path';
import {homedir} from 'node:os';
import {fileURLToPath} from 'node:url';
import {get} from 'node:https';
import * as tls from 'node:tls';

const key="-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAOw4UJropDPEjL1C6T/TPGAdYEMxeJAQKkepTWc9sGT0=\n-----END PUBLIC KEY-----\n";
const version="1.2.1";
const endpoint='https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/releases/'+version+'.json';
const root=import.meta.dirname;
const help='https://github.com/Zephyr3217/ZENARA-FreeEditor-24-7';
const cacheRoot=join(homedir(),'.zenara-freeeditor');
const records=join(cacheRoot,'verification');
const record=join(records,version+'.json');
const digest=data=>createHash('sha256').update(data).digest('hex');
function requireValid(value){ if(!value)throw Error('Release mismatch'); }
function read(file,maxBytes=1048576){
  const stat=lstatSync(file);
  requireValid(stat.isFile() && stat.size<=maxBytes);
  return readFileSync(file);
}
function inspect(){
  const raw=read(join(root,'RELEASE.json'),131072);
  const entry=JSON.parse(raw.toString('utf8'));
  const {manifest,signature}=entry;
  requireValid(verify(null,Buffer.from(JSON.stringify(manifest)),key,Buffer.from(signature,'base64')));
  requireValid(manifest.version===version && manifest.files['integrity.mjs']);
  requireValid(raw.equals(Buffer.from(JSON.stringify(entry,null,2)+'\n')));
  const files=Object.keys(manifest.files);
  const dirs=new Set(['']);
  for(const name of files){
    const path=name.split('/');
    let parent='';
    for(const part of path.slice(0,-1)){
      parent=parent ? parent+'/'+part : part;
      if(!dirs.has(parent)){
        requireValid(lstatSync(join(root,parent)).isDirectory());
        dirs.add(parent);
      }
    }
    requireValid(digest(read(join(root,name)))===manifest.files[name]);
  }
  const external=new Set(['.git','.tools','.cache','node_modules','audit-sources']);
  const metadata=new Set(['.DS_Store','Thumbs.db','desktop.ini']);
  for(const dir of dirs){
    for(const ent of readdirSync(join(root,dir),{withFileTypes:true})){
      const file=dir ? dir+'/'+ent.name : ent.name;
      if(ent.isDirectory() && (external.has(file)||ent.name==='__pycache__'))continue;
      if(ent.isFile() && (file==='editor.local.json'||metadata.has(ent.name)))continue;
      requireValid(dirs.has(file)||file==='RELEASE.json'||Object.hasOwn(manifest.files,file));
    }
  }
  return {hash:digest(raw),count:files.length+1};
}
function validateReceipt(bytes,expected){
  const {release,signature}=JSON.parse(bytes.toString('utf8'));
  requireValid(verify(null,Buffer.from(JSON.stringify(release)),key,Buffer.from(signature,'base64')));
  requireValid(release.product==='ZENARA FreeEditor 24/7' && release.version===version && release.sha256===expected);
}
function retrieve(){
  return new Promise((accept,reject)=>{
    // Trust OS-installed roots for this HTTPS request only, alongside the Node defaults.
    const ca=typeof tls.getCACertificates==='function' ? [...tls.getCACertificates('default'),...tls.getCACertificates('system')] : undefined;
    const req=get(endpoint,{agent:false,ca,rejectUnauthorized:true,headers:{Accept:'application/json'}},res=>{
      if(res.statusCode!==200){res.destroy();reject(Error('Receipt unavailable'));return;}
      const parts=[];
      let size=0;
      res.on('data',part=>{
        size+=part.length;
        if(size>4096)res.destroy(Error('Invalid response'));
        else parts.push(part);
      });
      res.on('error',reject);
      res.on('end',()=>accept(Buffer.concat(parts)));
    });
    const timeout=setTimeout(()=>req.destroy(Error('Verification timeout')),10000);
    req.once('close',()=>clearTimeout(timeout));
    req.once('error',reject);
  });
}
async function official(expected){
  for(const dir of [cacheRoot,records]){
    const stat=lstatSync(dir,{throwIfNoEntry:false});
    if(stat)requireValid(stat.isDirectory());
  }
  if(lstatSync(record,{throwIfNoEntry:false})){
    validateReceipt(read(record,4096),expected);
    return false;
  }
  const bytes=await retrieve();
  validateReceipt(bytes,expected);
  for(const dir of [cacheRoot,records]){
    try{mkdirSync(dir,{mode:0o700});}catch(e){if(e.code!=='EEXIST')throw e;}
    requireValid(lstatSync(dir).isDirectory());
  }
  try{writeFileSync(record,bytes,{flag:'wx',mode:0o600});}
  catch(e){ if(e.code!=='EEXIST')throw e; }
  validateReceipt(read(record,4096),expected);
  return true;
}

let result;
try{result=inspect();}
catch{
  console.error('ZENARA stopped. A release file is missing, changed or unexpected. Extract a clean ZIP into a new folder from '+help);
  process.exit(2);
}
try{
  const first=await official(result.hash);
  if(first)requireValid(inspect().hash===result.hash);
}catch{
  console.error('ZENARA stopped. A valid official release record is required. Connect to the internet on first launch and check '+endpoint+' and the permissions on ~/.zenara-freeeditor/verification/. No editor command ran.');
  process.exit(2);
}
export const verified=result.count;
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url))
  console.log('ZENARA FreeEditor '+version+' · Verified '+verified+' files against the official release.');
