import"./integrity.mjs";import{parseArgs as a}from"node:util";import{modeB as d}from"./lib/mode-b.mjs";import{readConfig as m,validateSlug as l}from"./lib/editor-core.mjs";const i=`FreeEditor24/7 · Stickman Mode B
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
sample and reserves an attempt. Start, status and frame never export video.`;try{const{values:e,positionals:s}=a({allowPositionals:!0,options:{shot:{type:"string"},layer:{type:"string"},dx:{type:"string"},dy:{type:"string"},help:{type:"boolean"},skill:{type:"string"},voice:{type:"string"},ambience:{type:"string"},mixed:{type:"boolean"},caption:{type:"string"},format:{type:"string"},seconds:{type:"string"},at:{type:"string"},"render-authorization":{type:"string"}}}),[o,t]=s;if(!o||e.help)console.log(i);else{const r={start:["voice","format","caption","mixed","ambience"],attach:["voice","caption","ambience","mixed"],status:[],layers:["shot"],move:["shot","layer","dx","dy"],doctor:["skill"],validate:["skill"],frame:["skill","at"],preview:["skill","seconds","render-authorization"]};if(!Object.hasOwn(r,o)||s.length!==(o==="doctor"?1:2)||Object.keys(e).some(n=>!r[o].includes(n)))throw Error(i);if(t&&l(t).length>50)throw Error("Use a name of up to 50 characters.");console.log(JSON.stringify(await d(m(),o,t,e),null,2))}}catch(e){console.error(JSON.stringify({error:e.message},null,2)),process.exitCode=1}
