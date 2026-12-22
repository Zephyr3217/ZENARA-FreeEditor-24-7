import{lstatSync as d,readFileSync as c}from"node:fs";import{createHash as l}from"node:crypto";const a=new URL("./integrity.mjs",import.meta.url);try{const e=d(a);if(!e.isFile()||e.size>65536||l("sha256").update(c(a)).digest("hex")!=="70a15cc4df7097893f2e3d0465dd6590a78c480c27aa5156708a08f651449e2d")throw Error("changed")}catch{console.error("ZENARA stopped before loading integrity.mjs. The checker is missing or changed. Extract a new official ZIP from https://github.com/Zephyr3217/ZENARA-FreeEditor-24-7"),process.exit(2)}const{verified:E}=await import(a.href);import{parseArgs as m}from"node:util";const{modeB:p}=await import("./lib/mode-b.mjs"),{readConfig:h,validateSlug:g}=await import("./lib/editor-core.mjs"),i=`FreeEditor24/7 · Stickman Mode B
Open MODE-B.md to start with a recording, existing layers or a finished video.
node mode-b.mjs start NAME [--voice INBOX_FILE] [--ambience FILE | --mixed] [--caption "WORDS"] [--format 16:9|9:16]
node mode-b.mjs attach NAME --voice INBOX_FILE --caption "WORDS" (--ambience FILE | --mixed)
node mode-b.mjs status NAME
node mode-b.mjs layers NAME [--shot 1]
node mode-b.mjs move NAME --shot 1 --layer 2 --dx 40 [--dy 10]
node mode-b.mjs doctor
node mode-b.mjs validate NAME
node mode-b.mjs frame NAME --at SECONDS
node mode-b.mjs preview NAME [--seconds 20] [--render-authorization "ACTUAL REQUEST"]

The last four commands need the optional trusted Code Engine. To use your
own installation pass --skill ABSOLUTE_SKILL_FOLDER. Preview encodes a
sample and reserves an attempt. Start, status and frame never export video.`;try{const{values:e,positionals:r}=m({allowPositionals:!0,options:{shot:{type:"string"},layer:{type:"string"},dx:{type:"string"},dy:{type:"string"},help:{type:"boolean"},skill:{type:"string"},voice:{type:"string"},ambience:{type:"string"},mixed:{type:"boolean"},caption:{type:"string"},format:{type:"string"},seconds:{type:"string"},at:{type:"string"},"render-authorization":{type:"string"}}}),[t,o]=r;if(!t||e.help)console.log(i);else{const s={start:["voice","format","caption","mixed","ambience"],attach:["voice","caption","ambience","mixed"],status:[],layers:["shot"],move:["shot","layer","dx","dy"],doctor:["skill"],validate:["skill"],frame:["skill","at"],preview:["skill","seconds","render-authorization"]};if(!Object.hasOwn(s,t)||r.length!==(t==="doctor"?1:2)||Object.keys(e).some(n=>!s[t].includes(n)))throw Error(i);if(o&&g(o).length>50)throw Error("Use a name of up to 50 characters.");console.log(JSON.stringify(await p(h(),t,o,e),null,2))}}catch(e){console.error(JSON.stringify({error:e.message},null,2)),process.exitCode=1}
