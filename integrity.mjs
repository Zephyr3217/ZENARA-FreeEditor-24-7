// ZENARA FreeEditor 24/7. Local, read-only release verification.
import {readFileSync, lstatSync} from 'node:fs';
import {createHash, verify} from 'node:crypto';
import {resolve, join} from 'node:path';
import {fileURLToPath} from 'node:url';

const releaseKey="-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEA9jh8529B6fzEqj4roq74H75BGHufSi8SRFSwALdr+WM=\n-----END PUBLIC KEY-----\n";
const root=import.meta.dirname;
function verifyFiles(){
  const release=JSON.parse(readFileSync(join(root,'RELEASE.json'),'utf8'));
  const bytes=Buffer.from(JSON.stringify(release.manifest));
  if(!verify(null,bytes,releaseKey,Buffer.from(release.signature,'base64')))throw Error('Release signature mismatch');
  for(const [name,hash] of Object.entries(release.manifest.files)){
    const file=join(root,name);
    if(!lstatSync(file).isFile())throw Error('Missing release file');
    if(createHash('sha256').update(readFileSync(file)).digest('hex')!==hash)throw Error('File changed: '+name);
  }
  return Object.keys(release.manifest.files).length;
}
try{
  const count=verifyFiles();
  if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url))
    console.log('ZENARA FreeEditor 24/7 · Verified '+count+' release files.');
}catch{
  console.error('ZENARA FreeEditor 24/7 stopped. A release file is missing or changed. Your media is untouched. Extract a fresh copy in a new folder from https://github.com/Zephyr3217/ZENARA-FreeEditor-24-7');
  process.exit(2);
}
