# Make a stickman animation with Mode B

Try making a presenter notice a light bulb. The presenter and the bulb are separate layers. You can move the bulb, change its timing and check the result without rebuilding the presenter. FreeEditor keeps these instructions in a file called `project.json`. The optional Stickman Code Engine draws the frames locally. Studio plays a linked video sample for review.

## 1. Choose your starting point

Start in chat even before setup. Your assistant checks FreeEditor first. If you prefer the terminal, complete [FreeEditor setup](README.md#3-connect-the-tools) first. Run the commands below from the folder containing `editor.mjs`. Stop on an error and fix that step before continuing.

**With an assistant**, open that same folder in a coding assistant that can read workspace instructions. Say this in chat.

> I don't have any idea what to do.

When asked what you have, say “A stickman idea” or “Continue my Mode B project called spark.” The [video-editor skill](.agents/skills/video-editor/SKILL.md) should help you choose one action, agree on the words and guide you through one decision at a time. If needed, select `$video-editor` or ask the assistant to read the skill and this guide. Ask before giving it access to sensitive material. Assistant services have their own privacy terms. The editor includes no chat service or hosted voice generator.

**Without an assistant**, choose the row that fits. The terminal provides commands and status checks. You supply the creative choices.

| What you have | Where to begin |
| --- | --- |
| An idea or a short recording | Start at step 2. No drawing skills needed. |
| A saved animation | Skip to step 3. Keep its existing name. |
| A Studio sample such as `spark-b001` | Run `node editor.mjs status spark-b001`. Use the `modeB.animation` name at step 3 for layer changes. |
| Only a finished MP4 | Follow [the ordinary clip workflow](README.md#5-make-a-first-cut-without-an-assistant). You can cut, title and mix a video. It contains no separate character or prop layers. |

## 2. Make your first scene

Choose a short unused name with lowercase letters, digits or hyphens, up to 50 characters. Replace `spark` throughout if you choose another name.

```sh
node mode-b.mjs start spark
```

You should see `created` and `recording: needed`. If you already did this in [the walkthrough](START-HERE.html), continue below. In your media folder, `mode-b/spark/project.json` now describes a silent landscape scene. You can explore the layers in step 3 before recording.

1. Record yourself saying “A small idea” in about two seconds. Save it as `idea.wav`. Record a few seconds of quiet room sound as `room.wav`. Put both files in the FreeEditor inbox. Use recordings you have permission to use.
2. Attach them to the same scene. Change the quoted words if you said something different.

```sh
node mode-b.mjs attach spark --voice idea.wav --ambience room.wav --caption "A small idea"
```

3. Look for `updated`, a backup location and the recording length. FreeEditor copies the audio, adjusts the motion timing to fit and shows one caption for the whole recording. Listen and adjust the caption timing in the source if needed. No automatic transcription runs.

This shortcut works on the silent landscape starter with a 0.5–4 second recording and up to 48 characters. If your recording already includes the sound mix, **replace** `--ambience room.wav` with `--mixed`. Only use that flag for a genuine premix. You can also supply these same audio and caption options directly to `start` for a new scene. Neither command replaces an existing recording.

For a longer story, start with `node mode-b.mjs start story --voice story.wav --ambience room.wav`. The first shot covers at most four seconds. Ask your assistant to divide the narration into actions, place one short caption at a time and complete the shots without gaps or overlaps. Back up the source before editing by hand. A vertical starter uses `--format 9:16` and needs its own layout, focal regions and caption band. Follow the [native portrait guide](https://github.com/doorlessai/stickman-video-director/blob/ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a/skills/directing-stickman-videos/references/b1-b2-b3-native-portrait.md).

## 3. Continue or change a layer

For a project from another installation, first **copy** its trusted `project.json` and required local inputs to a new `mode-b/NAME` folder inside your configured media folder. Keep the original. Use paths relative to the copied file with forward slashes. Leave outputs, private notes, shortcuts, symbolic links and executable code out. Use the native `@b1/` shorthand only for bundled B1 images.

```sh
node editor.mjs coach spark
node mode-b.mjs status spark
node mode-b.mjs layers spark --shot 1
```

The first two commands point to the next step and the last review. The third lists the shot’s top-level layers. Shots and layers count from 1. In the starter, layer 1 is the presenter and layer 2 is the bulb. A key is a saved position or property at a moment in the shot. The engine draws the motion between keys.

Try this optional edit to move the bulb 40 design units to the right.

```sh
node mode-b.mjs move spark --shot 1 --layer 2 --dx 40
```

The command offsets the position and its matching keys. Use `--dx=-40` to go left or `--dy=-20` to go up. The previous JSON is saved under `.history` in the animation folder. To recover it, keep a copy of your current scene and restore the saved JSON with its matching media. For different artwork, motion, gestures or new shots, work on the source with your assistant. A single picture cannot supply separate moving limbs.

## 4. Connect the optional Code Engine

You only need this runtime for native checks, still frames and video. If you already have it, run `node mode-b.mjs doctor`. For a separate installation set `FREEEDITOR_MODE_B` in your terminal to the full local path of the `directing-stickman-videos` folder, or append `--skill "FULL SKILL FOLDER"` to each native command. For a permanent local choice, add the optional `modeBSkill` property to your private `editor.local.json` with that same absolute folder path as a string. Use forward slashes in the path. The command flag takes priority, followed by the environment variable, then the saved setting. Keep it separate from other versions.

For a **new installation**, review [Stickman Video Director](https://github.com/doorlessai/stickman-video-director/tree/ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a), its [MIT license](https://github.com/doorlessai/stickman-video-director/blob/ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a/LICENSE) and [third-party notices](THIRD-PARTY-NOTICES.md). These manual downloads can take over a gigabyte. Use a short folder path and a platform supported by the native canvas and image packages. Run each line only when you are ready to download and install. Use an empty destination.

```sh
git clone --no-checkout https://github.com/doorlessai/stickman-video-director.git audit-sources/stickman-video-director
git -C audit-sources/stickman-video-director checkout --detach ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a
npm --prefix audit-sources/stickman-video-director/skills/directing-stickman-videos ci --ignore-scripts --no-audit --no-fund
node mode-b.mjs doctor
```

Look for `"ok": true`. FreeEditor checks the pinned runtime scripts and package files, then the installed versions of `@napi-rs/canvas` and `sharp`. Keep the matching local assets, fonts and notices. Use FreeEditor’s Node.js 22.12+ and configured FFmpeg and FFprobe. A mismatch means you should check the location and version before proceeding. Keep your working installation intact.

## 5. Inspect a still before making a video

```sh
node mode-b.mjs validate spark
node mode-b.mjs frame spark --at 1
```

Validation checks the complete timeline. If it fails, read the first error and check the recording, phrase lengths, shot times and meaningful motion. Choose a time in seconds inside the scene. For a clip under one second, use `--at 0.25`. Open the PNG path shown under `output`. Check that the presenter, bulb and caption are visible and clear. Repeat at another time or after a move. Still checks do not spend a video attempt.

## 6. Request a sample and review it in Studio

When you want to **encode a video sample**, ask your assistant explicitly or run the following command yourself. It renders up to three seconds, ending sooner if the scene ends. The default limit is 20 seconds and the maximum is 60.

```sh
node mode-b.mjs preview spark --seconds 3
```

The editor preserves a copy of the animation inputs and native report in the local outbox reservation. It checks the video, then creates a separate Studio project. Use the returned `project` name below. A reserved attempt counts even if it fails. Stop on failure. Another encode needs a fresh request and `--render-authorization "ACTUAL NEW REQUEST"` recording that request.

```sh
node check.mjs spark-b001
node preview.mjs spark-b001
```

Leave that terminal open. In a second terminal in the editor folder, run the next check and open the verified project link.

```sh
node production.mjs verify spark-b001
```

Watch and listen. Does the bulb move at the right moment? Can you understand the voice and read the line? Stop the preview with Ctrl+C. Return to step 3 for changes. If `changed` becomes `true`, the saved sample shows an earlier version. Verification flags it. Changes to the Studio cut do not change the original animation.

## 7. Finish the film

A linked sample is for review only. FreeEditor blocks its managed export. Complete the [native workflow](https://github.com/doorlessai/stickman-video-director/blob/ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a/skills/directing-stickman-videos/references/autopilot-runtime.md) for the actual film, including the style’s reference, audio, full playback, independent review and approval requirements. A technical pass cannot certify the performance, word timing or creative quality. After an explicitly requested native final, copy the approved MP4 to the inbox as a **new ordinary edit** for finishing. Keep the animation source for future changes.

The starter uses B1, the minimal hand-drawn style. The adapter accepts the common version 1 B1–B4 project format. Only the B1 landscape route has been exercised here. Other styles have additional artwork and review requirements. For specialized runtimes, scripts or unsupported assets, use their own workflow and bring the finished MP4 into FreeEditor.
