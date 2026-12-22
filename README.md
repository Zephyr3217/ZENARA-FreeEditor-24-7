# ZENARA FreeEditor 24/7

**Edit in chat. Preview in your browser. Keep your footage on your computer.**

[Windows PowerShell](https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/powershell/) · [Download ZIP](https://github.com/Zephyr3217/ZENARA-FreeEditor-24-7/archive/refs/heads/main.zip) · [Check your download](https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/) · [Editing options](INFORMATION.md) · [Two practice ideas](EXAMPLES.md) · [Free-use terms](LICENSE)

Free to use, including for monetized videos. Keep the editor files unchanged. Share the official link. Resale and modification of the ZENARA kit are prohibited. You can edit your own projects and videos freely.

## Start in your assistant

1. Choose [PowerShell on Windows](https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/powershell/) for a guided download with Git, or [download the ZIP](https://github.com/Zephyr3217/ZENARA-FreeEditor-24-7/archive/refs/heads/main.zip) and extract the whole archive. Stay online for the first launch of a new release. The editor verifies itself automatically.
2. Create or open a local project in [Codex](https://chatgpt.com/download/), Claude Code or another assistant that can read files and run commands. When it asks for a folder path, select the folder printed by PowerShell or the extracted folder containing both `editor.mjs` and `AGENTS.md`. If you already created the project, open this folder as its workspace.
3. Type **“Prepare set-up”** in chat. Review any downloads. At **Private media folder**, accept the suggested location or enter your own full path, such as `D:\VideoEdits` on Windows. Choose a separate local folder outside the editor and cloud sync. Confirm the paths before saving.
4. When setup is ready, type **“Open INFORMATION”** to browse editing options.
5. Put a clip you recorded into your media folder’s `inbox`. Ask for an edit, review it in the browser and request a final MP4 when you’re happy.

After you create a video project, find it under `projects/<project-name>` in your chosen media folder. Finished MP4s go in `outbox`. Try the fictional [Pencil Park and Button Bay examples](EXAMPLES.md) or [see editing requests and plan examples](EDIT-OPTIONS.md). The editor is free. Your AI assistant may have separate usage fees.

### Windows PowerShell without a ZIP

Open the [PowerShell quick start](https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/powershell/) on your computer. Review the block, choose **Copy PowerShell**, and paste it into a normal PowerShell window. You need [Node.js 22.12+](https://nodejs.org/) and [Git for Windows](https://git-scm.com/downloads/win). Stay online for the first run.

The command checks a separate launcher, clones the official repository to `$HOME\ZENARA\FreeEditor-1.2.2` and checks the release before running the editor’s readiness guide. It prints your project folder and any missing tools. It leaves your media and existing projects alone. Open that folder in your assistant and say **Prepare set-up**. To stay in PowerShell, use **Terminal setup** on the same page.

Run the same block again to check the saved launcher and files locally. It stops if protected files changed, even if someone replaced both the startup script and its checker. This protection applies while using that trusted block. Someone controlling a computer can still choose to run different code. Only use your own trusted settings and tools. Use a fresh version folder when you update.

### Add character voices

We recommend the **official ElevenLabs plugin** for voiceovers. Say **“Help me set up ElevenLabs for character voices.”** Sign in through your browser and pick a voice per character. A connected assistant can read your approved script file and generate the lines directly, saving you the copy and paste. Selected text goes to ElevenLabs and may use credits.

FreeEditor remembers the voice you approve for each character in your media folder until you change it. For a free local option, see [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx#setup). Follow the [voice setup guide](VOICES.md) for either option.

If this helps you make videos, you can [support ZENARA with a PayPal donation](https://www.paypal.com/qrcodes/p2pqrc/ES49VZ5HJ9JLU). Donations are optional. All editing features in this edition work without a donation.

Powered by [HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen and contributors. Editing skills draw on [Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit) by Nate Herk and contributors. [Full credits](CREDITS.md).

## Automatic verification

Start the editor as usual. Each official command checks the release before running. The regular commands work on their own. The PowerShell option adds an independent check before startup. For a check on its own, run `node editor.mjs verify`.

On the first run of each release, FreeEditor retrieves a small signed record from [the official verification site](https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/). The request includes the public version number. GitHub receives normal request metadata, including your IP address. Files, hashes from your computer, account details and projects are never uploaded. The response is data only.

A verified record is kept under `~/.zenara-freeeditor/verification/` in your home folder. Later launches validate the saved signature and installed files again, even offline. There is no background service. The record identifies that release and is not a live revocation list.

- **First launch offline** — Reconnect and run the command again. Commands stop without a valid record.
- **Damaged record** — If the record for your version is unreadable or invalid, move just that record out of the verification folder and retry online.
- **Changed files** — Extract a fresh official ZIP into an empty folder. Keep your original media and projects separate. A failed check never removes or uninstalls anything.
- **Updating** — Use a fresh folder. Old downloads keep their original startup behavior.

Every official entry point checks the packaged checker before importing it. The checker verifies the signed file list and every listed file. Extra files in release directories are flagged. Keep private work outside the kit. Local settings, Git metadata, installed tools, caches and dependencies are outside the release check.

### Checking an unfamiliar copy

Before running code from someone else, open the [independent browser check](https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/) and select only the extracted folder. The check runs on your device. A person who replaces all local startup code can also remove its checks. The independent page can detect changed files without executing them. It cannot remotely disable a modified copy.

## Start here

Make a local video edit from your footage, preview it in a browser, then decide when to export an MP4. Use a compatible coding assistant for guided editing or run the basic editor from a terminal. The download includes the editor, local instructions and an interactive guide. You supply the media, runtime tools and any assistant you want to use.

**Start in chat.** Use the PowerShell quick start above, extract the whole ZIP or clone this repository. Open the folder containing `editor.mjs` in a compatible coding assistant. Send this message, even if you have not set up Studio yet.

> Prepare set-up

The **First edit guide** appears in your conversation. The assistant checks your tools, helps with the first missing item and walks you through choosing a private media folder. If Studio is already set up, it takes you straight to your first edit or helps resume an existing one. Type your answer directly in chat. Hosts with inline HTML support can show the interactive guide. Other hosts can show the same checks and next question as text. A check never installs software or creates a project.

**Working without an assistant?** Double-click [START-HERE.html](START-HERE.html) in the extracted folder for the illustrated offline walkthrough. GitHub displays its source. The offline page never runs commands. Once Node is available, `node editor.mjs coach` checks readiness without saving settings.

**Making a stickman animation?** Complete the regular setup below first. Then follow [Mode B · Code Engine](MODE-B.md) to build or continue a layered animation. You can plan and move layers before installing the separate renderer. If you already have a finished MP4, skip the extra installation and use step 5.

**Want the 3D cartoon?** Say “idk what to do. I want the 3D stickman and chicken.” [Mode C · Blender](MODE-C.md) builds an editable three-second scene with Scout, Pip and a firefly. After Studio setup, use `node mode-c.mjs doctor` to check for a separate Blender installation. Only this option needs Blender.

**Making your own 3D character?** Ask “Help me make a reusable character and use it in my next video.” The [character library](CHARACTERS.md) checks for existing designs first. It saves each new model with a default picture and a side view. A ready-made robot is included as code. You can also use your own Blender model.

**Switching assistants?** [Orchestra 1.2](ORCHESTRA.md) is included. Say “Help me continue this edit with Orchestra. Keep workers off.” Your assistant can save decisions, pass the edit to another host and check what changed. You can also work alone. Manual handoffs use Node. The optional specialist scheduler uses Python 3.12+ and the standard library. Calling external models requires a separately configured worker and your approval.

## 1. Prepare your computer

Use a recent desktop browser. Open a terminal in the extracted folder containing `editor.mjs`. On Windows, open that folder in File Explorer, type `cmd` in its address bar and press Enter. On macOS or Linux, open Terminal and change into that folder. Keep the hidden `.agents` and `.claude` directories with the editor.

- Install [Node.js](https://nodejs.org/) 22.12 or newer with npm and [Git](https://git-scm.com/downloads). Reopen the terminal. Check `node --version`, `npm --version` and `git --version` separately.
- Get [FFmpeg with FFprobe](https://ffmpeg.org/download.html) for your operating system. They inspect sound and video and encode the output. Use a build with H.264 and AAC support. Keep them on your PATH, extract them under `.tools` here, or enter the full paths to both executables during setup.
- Leave room for your source, an editable copy and any exports. Choose a private media folder outside the editor and outside cloud sync.

## 2. Prepare the engine and preview browser

These are **manual downloads**. Review [Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit), its license and dependencies before continuing. The editor checks the exact Git revision and installed versions. Keep the engine’s Git metadata. An engine ZIP cannot satisfy this check.

For a new installation, run one command at a time from the FreeEditor folder. Stop on errors. The first two commands fetch and select the supported version. The third installs the locked packages inside that engine folder with lifecycle scripts disabled. There is no root npm install step.

```sh
git clone --no-checkout https://github.com/nateherkai/herk-edit-kit.git audit-sources/herk-edit-kit
git -C audit-sources/herk-edit-kit checkout --detach 10511e5af86fc47756ea89803b397422e2d89284
npm --prefix audit-sources/herk-edit-kit ci --include=dev --ignore-scripts --no-audit --no-fund
```

If you already have a working engine, avoid replacing its dependencies. Use `--engine` during setup with the absolute path of that pinned checkout.

For preview checks and rendering, use Chrome Headless Shell. If you need it, the engine's browser helper downloads this build for supported platforms into `.tools/browser` when you run the following command.

```sh
node audit-sources/herk-edit-kit/node_modules/@puppeteer/browsers/lib/main-cli.js install chrome-headless-shell@152.0.7928.2 --path .tools/browser
```

You can also provide a compatible existing Chrome Headless Shell executable. A regular browser is still needed to view your project. Browser builds and system libraries vary by platform. The walkthrough was exercised on Windows.

## 3. Connect the tools

```sh
node editor.mjs setup
```

1. Check the suggested paths. Press Enter to accept one or paste a full local path to the executable. Setup searches PATH and the editor’s `.tools` folder.
2. Choose a dedicated media folder. A path under your home folder is suggested. Change it if your Videos folder syncs online.
3. Look for OK next to each tool. Fix any item marked FIX, run setup again and type `y` to save. Look for **Setup ready** and keep the printed inbox location.

Setup saves `editor.local.json` locally. It creates `inbox` for originals, `projects` for editable copies, `outbox` for exports, `Characters` for models and references, and `sounds` and `profiles` for optional local resources. It never downloads tools or overwrites saved settings. Running `npm start` reopens setup or checks existing settings. Use `node editor.mjs setup --check` for a check without saving. Use `node editor.mjs --help` for path options. If tools move, correct the local paths in your settings file and rerun the check.

## 4. Ask for interactive guidance

Open **the FreeEditor folder** in an assistant that can read workspace instructions and local files, such as a compatible Codex or Claude Code host. Open a chat in that workspace. A new project does not need a file yet. If you already have one, name it so the assistant can continue it.

> I don't have any idea what to do.

For a specific path, add “I want a Mode B stickman animation”, “I want the Mode C 3D cartoon” or the name of an existing project.

The included [video-editor skill](.agents/skills/video-editor/SKILL.md) tells the assistant to guide you **one step at a time**. After the tool and folder checks, expect a question about your starting point. Pick a video, a voice recording, just an idea, or an existing edit. For example, if you have only an idea, the assistant can suggest a three-shot plan and help you decide what to record first. It should wait for your answers, recommend a shape and duration, agree on a plan, then build and check the preview when you ask it to.

**If the assistant does not pick up the skill**, select `$video-editor` where supported, or send this message.

> Read AGENTS.md and .agents/skills/video-editor/SKILL.md in this FreeEditor folder. Follow the guided conversation. I don't have any idea what to do.

A host that opens only the generated project folder may miss the instructions. Reopen the editor folder and give the assistant the project name. If it cannot run commands, ask for one command at a time. Host support, permissions, accounts, fees and data handling vary. No AI service or model is bundled. The terminal command `node editor.mjs coach` checks this installation and gives a read-only next step without chat. A chat host can display the HTML fragment from `node editor.mjs coach --chat`. Its controls show a snapshot and can request a follow-up where supported. The assistant reruns checks when asked. Add your project name to get a suggestion for a saved edit. Run `node editor.mjs guide` to replay the steps.

## 5. Make a first cut without an assistant

Skip this example if you already started the project in chat. Run each command from the editor folder.

1. Copy a short MP4 you own into the inbox as `clip.mp4`. Use `node editor.mjs inspect clip.mp4` to see its duration, dimensions and sound. A full local source path in quotes also works.
2. Run `node editor.mjs new first-cut --source clip.mp4 --format 16:9`. This creates `projects/first-cut`, verifies a copy and preserves the original. Use a unique name made of lowercase letters, numbers and hyphens. Choose `9:16` for portrait or `1:1` for square. Omit the format to preserve the source dimensions.
3. Open `plan.json` in that project in a text editor. The initial plan keeps the entire clip. For a shorter edit, change `start` and `end` within the first clip, measured in source seconds. For example, use 1 and 4 to keep three seconds from a video longer than four seconds. Keep the original source duration and asset path intact.
4. Save the plan, run `node compose.mjs first-cut`, then `node check.mjs first-cut`. Check that the overall result says `"ok": true`. The composer builds an editable `index.html` and a timeline. It does not choose cuts for you.
5. Start `node preview.mjs first-cut`. Leave it running. In another terminal in the editor folder run `node production.mjs verify first-cut`. When `previewVerified` is true, open the returned link on the same computer. Play the beginning, jump to a cut, check sound and watch the ending. Stop the preview with Ctrl+C.
6. Change the plan, then run `node compose.mjs first-cut --revise`. It archives the previous generated composition. Repeat the checks. If someone customized the HTML, save a backup and edit the custom version directly. The composer refuses to overwrite it.

### What each feature does

| Goal | How to use it |
| --- | --- |
| Reorder shots | In the plan, duplicate a clip entry, give each a unique ID, adjust source seconds, then arrange entries in playback order. Rebuild and check. |
| Fit the frame | Keep `framing.mode` at `contain` to preserve the full frame. Use `cover` to fill it, then inspect cropped edges. |
| Add a title or label | Add a top-level `"title": "Day one"` or `"labels": [{"text":"Morning","start":0,"end":1}]` to the JSON object with appropriate commas. Label times use edited seconds. Avoid overlaps. |
| Choose typography | Open the [style preview](.agents/skills/video-editor/assets/style-preview.html) locally. Pick a canvas, load an optional still and compare sizes. The downloaded values are suggestions for a custom edit. |
| Change sound or add captions | Set `audio.preserveSource` to false to mute. Use a custom composition for mixing, caption timing and multiple sources. Provide verified speech or timestamps. No transcription service runs automatically. |
| Create a narrated or animated sequence | Ask the assistant to use `--narrated` on inspection and project creation. Follow [visual coverage](.agents/skills/video-editor/references/narration-visuals.md) for local HTML, GSAP, footage and a timed visual plan. Use `node production.mjs coverage first-cut --sample` on that custom project. |
| Reuse approved artwork | Build an approved asset catalog as described in the visual coverage guide. Search with `production.mjs assets` and copy a verified match with `production.mjs reuse`. |
| Study a reference | With permission to use that file, run `node production.mjs reference first-cut --source "ABSOLUTE_PATH" --duration 10`. Replace the path with a file inside your media folder. Review the local report for likely cut and audio cues. |
| Return to an edit | Run `node editor.mjs status first-cut`. For optional stage records, use `node production.mjs init first-cut`, record completed stages with `checkpoint` and their actual artifacts, then use `node production.mjs resume first-cut`. See `node production.mjs --help`. |
| Check an MP4 | Use `node production.mjs quality first-cut --source "ABSOLUTE_PATH" --audio` with the actual exported file. Use `--silent` instead for a silent edit. Play the file yourself as well. |

## 6. Export when ready

You can review as many local playback sessions as needed without encoding. Only run the following when you decide to export. For an optional draft MP4 use `node editor.mjs render first-cut --quality draft`. One managed draft attempt is available by default. Failed or interrupted attempts also count.

A final or further attempt requires an explicit request. Replace REQUEST with the actual authorization in quotes. It is stored locally. The flag records your decision and does not authenticate an identity.

```sh
node editor.mjs render first-cut --quality high --final --render-authorization "REQUEST"
```

Check the versioned MP4 in `outbox/first-cut`. Keep the editable folder and source. No automatic retries, uploads or publishing. Use the managed commands to retain these safeguards. Direct engine actions can bypass them.

## Troubleshooting and boundaries

- **Tool not found** — reopen your terminal, check that it is in the editor folder, and run setup again. Point to the program file, including its extension on Windows.
- **Engine mismatch** — keep any modified checkout intact. Use a separate clean checkout at the supported commit and install its locked packages. The browser helper requires that installation.
- **Project already exists** — use status and continue, or give a genuinely new edit another name.
- **Preview fails** — keep the server running and use the same port on both commands, for example `--port 3020`. Check local assets, browser libraries and codec support. If you see a revision change, inspect the changed files before rechecking.
- **Checks and privacy** — the validator accepts one known root timing warning only when HyperFrames lint passes and that is the sole preflight blocker. Optional online plugins or telemetry may be blocked during preview. Checks do not certify creative quality. The network guard applies to the supplied processes. Your operating system, browser and assistant have separate network settings. Only open projects and HTML that you trust.
- **Keep local data out of Git** — never publish your settings, media, generated projects, prompts, logs or transcripts. Check for personal paths before sharing diagnostic text.

See [third-party notices](THIRD-PARTY-NOTICES.md) for external components and rights.
