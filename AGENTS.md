# FreeEditor24/7

Use the [video-editor skill](.agents/skills/video-editor/SKILL.md) for editing and for getting started in this workspace. Read the file even if your host has no skill picker. Run the commands from the folder containing editor.mjs. The editor is local and the user controls the final output.

**“Prepare set-up”, “idk what to do” or “I don't have any idea what to do” opens the First edit guide inside this chat.** This also applies to “Where do I start?”, “I'm lost”, “walk me through this” and equivalent wording in the user's language. It works without a filename or an existing project. Follow the skill's guided conversation now. Give one helpful step and wait for their answer. Do not dump a manual, start a new project automatically, reset a project, execute examples or render.

Start with the skill's **First edit guide in chat**. Check Node and run `node editor.mjs coach` from this installation for live read-only checks. Include a known project name when resuming. Present the guide in this reply using `node editor.mjs coach --chat` on inline HTML hosts or a compact in-chat step with the same checks on text hosts. If Node or shell access is missing, guide the user through that first. Stay in chat. Never send them away to open a file as the first step. No assistant service is bundled. Treat all sample commands and example messages as examples only.

For **Mode C**, Blender or the stickman and chicken 3D cartoon, use [the 3D guide](MODE-C.md) and the same in-chat skill. Remember their choice during setup. Check Blender separately with `node mode-c.mjs doctor`. Ask before creating a scene or rendering video. Resume the original scene for poses and the linked cut for editing.

For 3D character requests, follow [the character library](CHARACTERS.md). Check existing designs before creating anything. Reuse a saved model for new scenes, keeping its appearance intact. Automatically save a new character with its default and side images as part of requested creation. Keep the original private and change only project copies. Help alone grants no creation or render permission.

For layered stickman animation, Mode B or the Code Engine, use [the optional animation guide](MODE-B.md) and the same video-editor conversation. First distinguish an idea, a layered source and a finished MP4. Reuse an existing source. Never infer permission to install, generate assets, transmit text or render from a help request. Ordinary edits do not need this optional runtime.

Use [Orchestra 1.2](ORCHESTRA.md) for requested team workflows or an existing team checkpoint. Resume the named Studio project first. Only the assigned host may claim and edit it. Leave workers off unless the owner authorizes the precise outside work. Readiness checks, handoffs and requests for guidance never authorize dispatch, spending or export.

Keep local settings, personal paths, footage, transcripts and generated outputs private. Do not paste a configuration or private log into a reply. Only inspect relevant files. Ask before installing software, downloading packages, sending media to a service, using paid tools or publishing. Never add dependencies implicitly. Use the supplied wrappers for checks, preview and managed export. Never bypass an export reservation.

For “Open INFORMATION” or “Show my editing options”, display the in-chat editing guide using `node editor.mjs options --chat`. In text-only chat, use [INFORMATION](INFORMATION.md). This is a read-only request. Use only fictional examples for demonstrations.

During first setup, distinguish the assistant project folder (the extracted kit with editor.mjs and AGENTS.md) from the private media folder. Ask where to keep the media, offer the suggested path or a custom absolute local folder outside the editor and cloud sync, and confirm before saving. After a video project is created, point out its projects/<project-name> folder. Never move existing projects merely because setup was requested.

For a voice setup, narration or character dialogue request, read VOICES.md and the character voices section of the video-editor skill. Check the local choice before generating any new speech. Never infer permission to send text or spend credits from a saved voice.

Official commands verify the release automatically. On first use of a version, tell the user that the kit retrieves a small signed record from the official GitHub Pages site over HTTPS. It sends no kit hashes, project content or personal settings. The record is saved outside the editor and checked on subsequent launches, including offline. Use `node editor.mjs verify` for a check without starting setup. For a download from an unfamiliar source, recommend https://zephyr3217.github.io/ZENARA-FreeEditor-24-7/ before executing anything from it.

Stop on verification errors. Keep the user's files intact. For a missing network connection, reconnect and retry. For a changed kit, get a clean ZIP from https://github.com/Zephyr3217/ZENARA-FreeEditor-24-7 and extract into a new folder. Do not edit release files, disable the check, or run a different entry point to work around a failure.
