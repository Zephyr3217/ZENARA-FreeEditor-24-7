import"../integrity.mjs";import{createInterface as _}from"node:readline/promises";import{spawnSync as y}from"node:child_process";import{delimiter as M,dirname as k,isAbsolute as C,join as i,resolve as D,relative as P,sep as B}from"node:path";import{homedir as x}from"node:os";import{existsSync as l,statSync as w,readFileSync as v,realpathSync as R,readdirSync as G}from"node:fs";import{initConfig as U,readConfig as F,localEngineBin as q,localPath as b,contained as S,canonical as h,PINNED_ENGINE_COMMIT as J}from"./editor-core.mjs";const m=D(import.meta.dirname,".."),E=i(m,"audit-sources","herk-edit-kit"),g={ffmpeg:"FFmpeg",ffprobe:"FFprobe",browser:"Chrome Headless Shell"},N=["inbox","projects","outbox","profiles","sounds","Characters"],re=`FreeEditor24/7  ·  ZENARA Studio

1. In this folder, tell your assistant “idk what to do” to see the First
   edit guide and check your tools in chat. Run node editor.mjs coach
   for a read-only check here. START-HERE.html also works offline.
   Say “Open INFORMATION” in chat or choose Options in the setup guide.
   Open INFORMATION.html offline to search editing and animation options.
2. Prepare Node 22.12+, Git, the pinned engine, FFmpeg, FFprobe and Chrome
   Headless Shell as shown in step 2. Setup never downloads tools.
3. Run node editor.mjs setup in this folder. Check paths before confirming.
   Run node editor.mjs setup --check any time to inspect without saving.
4. Copy a video into the reported inbox as clip.mp4. Open this folder in
   your editing assistant and ask it to use the video-editor skill.
   Say “I don't have any idea what to do” for one question at a time.
   Without an assistant, node editor.mjs coach suggests one next step.
   Ask “Show my editing options” or run node editor.mjs options for a list.
   For layered stickman animation, read MODE-B.md. Explore the commands
   with node mode-b.mjs --help. The Code Engine is a separate download.
   For a 3D stickman and chicken, see MODE-C.md. Run node mode-c.mjs
   doctor to check for Blender. Both animation tools are optional.
   For recurring 3D characters, run node mode-c.mjs characters and see
   CHARACTERS.md. The library keeps the model and two pictures.
   For saved team handoffs, read ORCHESTRA.md or ask about Orchestra.
   Check the optional scheduler with node orchestra.mjs doctor.
5. Working manually? Run each line in order for a basic full-length cut.
   node editor.mjs new first-cut --source clip.mp4 --format 16:9
   node compose.mjs first-cut
   node check.mjs first-cut
   node preview.mjs first-cut
   Leave preview running. In another terminal in this folder, run
   node production.mjs verify first-cut
   Open the verified link. Check timing, text and sound. Ctrl+C stops preview.
6. To revise a generated edit, change plan.json inside projects/first-cut,
   then run node compose.mjs first-cut --revise and check again. Review the
   export rules in README.md. A final MP4 needs an explicit request.
   Use node editor.mjs status first-cut to return to the same project.`;function f(o){try{return w(o).isFile()}catch{return!1}}function j(o){const s=process.platform==="win32"?o+".exe":o,r=(process.env.PATH||"").split(M).filter(e=>C(e)&&!/^[/\\]{2}/.test(e));for(const e of r)if(f(i(e,s)))return i(e,s);function t(e,n){if(f(i(e,s)))return i(e,s);if(n===0||!l(e))return;let a;try{a=G(e,{withFileTypes:!0})}catch{return}for(const c of a){if(!c.isDirectory())continue;const u=t(i(e,c.name),n-1);if(u)return u}}return t(i(m,".tools"),5)}function K(o){if(!l(i(o,".git")))throw Error("Git checkout missing. Follow “Get the tools” in START-HERE.html, then run setup again.");const s=q({engine:o});if(!f(s))throw Error("HyperFrames CLI missing.");const r=R(o),t=JSON.parse(v(i(r,"package-lock.json"),"utf8"));for(const[e,n]of[["gsap","dist/gsap.min.js"],["playwright-core","index.mjs"],["puppeteer-core","package.json"]]){const a=S(r,R(i(r,"node_modules",e))),c=JSON.parse(v(i(a,"package.json"),"utf8")).version;if(!c||c!==t.packages["node_modules/"+e]?.version||!f(i(a,n)))throw Error(e+" is missing or differs from the engine lockfile.")}}function L(o,s){if(!s||!f(b(s,g[o])))throw Error("Executable not found.");const r=o==="browser",t=y(s,[r?"--version":"-version"],{encoding:"utf8",windowsHide:!0,timeout:8e3,maxBuffer:1024*1024}),e=(t.stdout||t.stderr||"").trim().split(/\r?\n/)[0],n=r?/Chrome|Chromium/i:new RegExp("^"+o+" version ","i");if(t.error||t.status!==0||!n.test(e))throw Error("Could not verify "+g[o]+". Check its path and runtime libraries.");return e.slice(0,72)}function W(o,s,r){const t=h(b(o,"Media folder"));if(k(t)===t||t===h(x()))throw Error("Choose a dedicated media folder.");for(const e of[m,r]){const n=P(h(e),t);if(!n||!C(n)&&!n.startsWith(".."+B)&&n!=="..")throw Error("Store media outside the editor and engine folders.")}if(l(t)&&!w(t).isDirectory())throw Error("The media path is a file.");for(const e of N){const n=S(t,h(i(t,e)));if((s&&e!=="Characters"||l(n))&&!w(n).isDirectory())throw Error("Check your "+e+" folder.")}}function O(o){const r={engine:o.engine||E,mediaRoot:o["media-root"]||i(x(),"Videos","FreeEditor")};r.ffmpeg=o.ffmpeg||j("ffmpeg");const t=r.ffmpeg&&i(k(r.ffmpeg),process.platform==="win32"?"ffprobe.exe":"ffprobe");return r.ffprobe=o.ffprobe||(t&&f(t)?t:j("ffprobe")),r.browser=o.browser||j("chrome-headless-shell"),r}function T(o,s){const r=[];function t(e,n,a,c){try{r.push({id:e,name:n,ok:!0,detail:a()})}catch(u){r.push({id:e,name:n,ok:!1,detail:u.message,fix:c})}}t("node","Node.js",()=>{const[e,n]=process.versions.node.split(".").map(Number);if(e<22||e===22&&n<12)throw Error("Node 22.12 or later is required.");return process.version},"Use Node.js 22.12 or later and reopen the terminal."),t("git","Git",()=>{const e=y("git",["--version"],{windowsHide:!0,encoding:"utf8",timeout:5e3});if(e.status!==0||!/^git version /i.test(e.stdout))throw Error("Git is unavailable.");return e.stdout.trim()},"Check for an existing Git installation and reopen the terminal."),t("engine","Herk + dependencies",()=>(K(b(o.engine,"Engine")),J.slice(0,10)),"Use the exact checkout and locked dependencies from step 2. Keep any edited checkout separate.");for(const[e,n]of Object.entries(g))t(e,n,()=>L(e,o[e]),"Use the full executable path for --"+e+" or follow step 2.");return t("media","Media folder",()=>(W(o.mediaRoot,s,o.engine||E),o.mediaRoot),"Use a dedicated local folder outside this repository."),r}function $(o,s){const r=T(o,s);for(const{name:t,ok:e,detail:n,fix:a}of r)console.log(e?"  OK    "+t+"  "+n:"  FIX   "+t+" — "+n+`
        `+a);return r.every(t=>t.ok)}function V(){const o=i(k(process.execPath),"node_modules","npm","bin","npm-cli.js"),s=f(o),r=y(s?process.execPath:"npm",s?[o,"--version"]:["--version"],{windowsHide:!0,encoding:"utf8",timeout:5e3,env:{...process.env,npm_config_offline:"true",npm_config_update_notifier:"false",npm_config_logs_max:"0"}});return r.status===0&&/^\d+\.\d+\./.test(r.stdout)}function ne(o={}){const s=i(m,"editor.local.json"),r=l(s);let t,e=!0;if(r)try{t=JSON.parse(v(s,"utf8")),e=t?.schemaVersion===1&&t?.transcription?.provider==="disabled"}catch{e=!1}if(!r||!e)try{t=O(o)}catch{t={engine:E}}const n=T(t,r&&e).map(({id:d,name:H,ok:I})=>({id:d,name:H,status:I?d==="media"&&(!r||!e)?"choose":"ready":"fix"})),a=V(),c=n.find(d=>d.id==="engine").status==="ready";if(n.splice(1,0,{id:"npm",name:"npm",status:a?"ready":c?"optional":"fix"}),r&&e&&!n.some(d=>d.status==="fix"))try{F()}catch{e=!1}const u=n.find(d=>d.status==="fix"),p=e?u?.id||(r?null:"library"):"settings",A=p?["settings","media","library"].includes(p)?3:2:4;return{saved:r,ready:!p,step:A,first:p,checks:n}}function X(o){return o.trim().replace(/^(["'])(.*)\1$/,"$2")}async function se(o={}){if(console.log(`
FreeEditor24/7  ·  Local setup
Open START-HERE.html for the six-step guide.
`),o.yes&&o.check)throw Error("Choose --check or --yes.");const s=l(i(m,"editor.local.json")),r=!o.check&&!o.yes&&!s&&process.stdin.isTTY;let t;try{let e;if(s){console.log("Using saved settings. Path options are ignored. No settings will change.");try{e=F()}catch(n){throw Error("Cannot read the saved paths. "+n.message+`
Restore the missing tool or correct editor.local.json locally. Your settings were preserved.`)}}else if(e=O(o),r&&l(i(engine,".git"))){t=_({input:process.stdin,output:process.stdout}),console.log("Press Enter to keep a suggested path. Use only trusted local tools. Ctrl+C cancels.");for(const[n,a]of Object.entries({...g,mediaRoot:"Private media folder"})){const c=await t.question(a+(e[n]?" ["+e[n]+"]":" (full path)")+`
> `);c.trim()&&(e[n]=X(c))}}if(!$(e,s))return console.log(`
Resolve the items marked FIX and rerun node editor.mjs setup. Nothing was saved.`),!1;if(!s){if(o.check||!t&&!o.yes)return console.log(`
Tools found. Nothing saved. Run node editor.mjs setup in a terminal to finish.`),!!o.check;if(console.log(`
Create `+N.join(", ")+" under the media folder above and save paths in editor.local.json."),console.log("Choose storage outside cloud sync. Keep your settings file private."),!o.yes&&!/^y(es)?$/i.test((await t.question("Save these settings? [y/N] ")).trim()))return console.log("Cancelled. No settings or folders created."),!0;e=U(e).config}return console.log(`
Setup ready. Copy a video here as clip.mp4
`+i(e.mediaRoot,"inbox")+`

Open START-HERE.html at step 4 or run node editor.mjs guide.
For a layered stickman project, see MODE-B.md. No project or export was created.`),!0}finally{t?.close()}}export{re as guide,ne as readiness,se as setup};
