import"./integrity.mjs";import{menu as g}from"./lib/edit-options.mjs";import{findMedia as y,addMedia as b,optionsReport as E,organizeInbox as w}from"./lib/edit-library.mjs";import{parseArgs as j}from"node:util";import{existsSync as c,realpathSync as l}from"node:fs";import{isAbsolute as S,join as d}from"node:path";import{coach as R,chatGuide as x,chatOptions as A,asksForGuidance as m,guideTopic as p}from"./lib/coach.mjs";import{guide as T,setup as k}from"./lib/first-use.mjs";import{contained as f,initConfig as O,readConfig as C,doctor as B,inspectSource as I,createProject as P,renderProject as v,projectStatus as F,resolveProject as L}from"./lib/editor-core.mjs";import{routeRequest as N}from"./lib/workflow-router.mjs";import{checkCreativePlan as U}from"./lib/creative-coverage.mjs";function u(e,o){if(!o)throw Error("Supply a filename from your inbox or an absolute local path.");if(S(o))return o;if(/[\\/:]/.test(o)||o==="."||o==="..")throw Error("Supply just the inbox filename or a full local path.");const t=f(e.mediaRoot,l(d(e.mediaRoot,"inbox"))),n=d(t,o);if(!c(n))throw Error("No such file in your inbox: "+o);return f(t,l(n))}const h=`ZENARA Studio · FreeEditor24/7 (local video editing; cloud transcription disabled)

FILE means an inbox filename or an absolute local path.
node editor.mjs init --media-root ABS --ffmpeg ABS --ffprobe ABS [--engine ABS] [--browser ABS]
node editor.mjs doctor
node editor.mjs options [PROJECT]   Available controls or check an edit plan
node editor.mjs options --chat      Browse INFORMATION in chat
node editor.mjs find QUERY [--project PRIOR_PROJECT]
node editor.mjs folders NAME --kind script|voice|character|reference|footage|music|custom [--people LIST] [--episodes LIST] [--custom NAME] [--apply]
node editor.mjs add-media PROJECT --source INBOX_RELATIVE_FILE | --from-studio --source FILENAME
node mode-b.mjs --help              Optional layered stickman animation
node mode-c.mjs --help              Optional Blender 3D cartoon
node --import ./lib/local-render.mjs lib/studio-work.mjs resume SLUG
node editor.mjs inspect FILE [--narrated]
node editor.mjs new SLUG --source FILE [--profile general] [--format 9:16|16:9|1:1] [--narrated]
node editor.mjs render PROJECT [--quality draft|standard|high] [--final] [--render-authorization "USER REQUEST"]
node editor.mjs status PROJECT
`;try{const{values:e,positionals:[o,t]}=j({allowPositionals:!0,options:{"from-studio":{type:"boolean"},kind:{type:"string"},people:{type:"string"},episodes:{type:"string"},custom:{type:"string"},apply:{type:"boolean"},project:{type:"string"},chat:{type:"boolean"},yes:{type:"boolean"},check:{type:"boolean"},"media-root":{type:"string"},ffmpeg:{type:"string"},ffprobe:{type:"string"},engine:{type:"string"},browser:{type:"string"},source:{type:"string"},profile:{type:"string"},production:{type:"string"},existing:{type:"boolean"},narrated:{type:"boolean"},format:{type:"string"},quality:{type:"string"},"render-authorization":{type:"string"},final:{type:"boolean"},help:{type:"boolean"}}});if(e["from-studio"]&&o!=="add-media")throw Error("Use --from-studio with add-media only.");const n=["options","information"].includes(o)&&!t||o==="route"&&!e.production&&!e.narrated&&/^\s*(?:(?:show|list|open|browse)(?: me)?|what are)?\s*(?:(?:all|my|the|our|available|freeeditor) )*(?:information|(?:editing |editor |edit )?(?:options|controls|skills))(?: in chat)?[.?!\s]*$/i.test(t);if(e.chat&&!n&&o!=="coach"&&!(o==="route"&&(m(t)||p(t))))throw Error("Use --chat with options, coach or a guided request.");const s=!o&&!c(d(import.meta.dirname,"editor.local.json"));if((e.check||e.yes)&&o!=="setup"&&!e.help)throw Error("Use --check or --yes with node editor.mjs setup only.");if(e.help||!o&&!s)process.stdout.write(`FreeEditor24/7 · Open START-HERE.html for the interactive guide.
node editor.mjs setup [--check | --yes] [--media-root ABS] [--ffmpeg ABS] [--ffprobe ABS] [--browser ABS] [--engine ABS]
  --check inspects only. --yes creates new settings with the given or detected paths.
node editor.mjs guide              First edit, review and export steps
node editor.mjs coach [PROJECT]    Check tools and suggest one next step
  --chat prints the First edit guide for an inline HTML chat host.

`+h+`
node editor.mjs route "REQUEST" [--production general|gameplay] [--existing] [--narrated]
`);else if(o==="guide"||s&&!process.stdin.isTTY)console.log(T);else if(o==="setup"||s)try{await k(e)||(process.exitCode=1)}catch(r){console.error(r.message+`
Open START-HERE.html for help.`),process.exitCode=1}else{let r;if(n)r=g;else if(o==="coach"||o==="route"&&!e.production&&!e.narrated&&(m(t)||!e.existing&&p(t)&&!/\b(?:keyframes?|revision notes?|srt|b-roll|mix(?:er)?)\b/i.test(t)))r=R(o==="coach"?t:void 0,e.existing,o==="route"&&p(t),e);else if(o==="init")r=O({mediaRoot:e["media-root"],ffmpeg:e.ffmpeg,ffprobe:e.ffprobe,engine:e.engine,browser:e.browser});else{const i=C();if(o==="doctor")r=B(i);else if(o==="route")r=N(t,i,{production:e.production,existing:e.existing,narrated:e.narrated},import.meta.dirname);else if(o==="options")r=E(i,t);else if(o==="folders")r=w(i,t,e);else if(o==="find")r=y(i,t,e.project);else if(o==="add-media")r=b(i,t,e.source,{fromStudio:e["from-studio"]});else if(o==="inspect")r=I(u(i,t),i,{narrated:e.narrated});else if(o==="new")r=P(i,{slug:t,source:u(i,e.source),profile:e.profile,format:e.format,narrated:e.narrated});else if(o==="render"){const a=U(L(i,t));a&&!a.ok?r=a:r=v(i,{project:t,quality:e.quality,final:e.final,renderAuthorization:e["render-authorization"]})}else if(o==="status")r=F(i,t);else throw new Error(`Unknown command: ${o}
${h}`)}process.stdout.write((e.chat?n?A():x(r):JSON.stringify(r,null,2))+`
`),r.ok===!1&&(process.exitCode=1)}}catch(e){process.stderr.write(JSON.stringify({error:e.message,...e.export?{export:e.export}:{}},null,2)+`
`),process.exitCode=1}
