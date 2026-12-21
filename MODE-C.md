# Mode C · Scout and Pip

Make a three-second cartoon without supplying artwork. Scout the stickman lets a firefly go. Pip the chicken jumps, misses and gets a surprise passenger. Both characters, the firefly, scenery and camera stay editable in Blender. The clip is silent.

**Your own character** can start with a description or a trusted local Blender model. Follow [the character library](CHARACTERS.md) for a reusable design and its default picture. The meadow example below saves Scout and Pip on first use and reuses them on subsequent runs. The firefly is part of this scene.

## 1. Start in chat

Open the extracted FreeEditor folder in your coding assistant and say

> idk what to do. I want to make the 3D stickman and chicken cartoon.

The assistant can check the [regular Studio setup](README.md), check Blender and ask one question at a time. If it misses the guide, ask it to read `.agents/skills/video-editor/SKILL.md`. You can also follow the steps below from a terminal in the folder containing `editor.mjs`. Skip creation when returning to an existing scene.

## 2. Check Blender

```sh
node mode-c.mjs doctor
```

This checks the installed Blender version. The first still tests graphics support. Blender is optional and separate from Studio and [Mode B](MODE-B.md). No Stickman runtime, separate Python installation, paid service or API key is needed here. The helper accepts Blender 4.5 and 5.x. Tested with Blender 5.3.1 on Windows. Your graphics hardware needs to support EEVEE.

If Blender is missing, choose whether to install it yourself from [Blender](https://www.blender.org/download/) or continue with an ordinary clip. The assistant must ask before downloading or installing anything. If the check missed your trusted installation, append `--blender "FULL PATH TO BLENDER EXECUTABLE"` to each Blender command or set the `FREEEDITOR_BLENDER` environment variable. Replace the quoted placeholder with the actual executable path.

## 3. Create a scene once

Choose a short lowercase name with letters, digits or hyphens. Use the same name throughout. This example makes a wide video.

```sh
node mode-c.mjs start meadow
```

For a vertical video, add `--format 9:16` to that command before running it. Pip is golden by default. You can also choose `--color berry` or `--color mint`. The command creates `mode-c/meadow/scene.blend` inside your private media folder. Keep the whole scene folder. Starting again with the same name will stop to protect it.

## 4. Look at a still and change one thing

```sh
node mode-c.mjs frame meadow --at 1.17
```

Open the resulting PNG. Try `--at 2` for the jump or `--at 2.95` for the landing. Each check saves a new still without spending the video draft.

To adjust a pose, open your own `scene.blend` in Blender. Use camera view and rendered shading to see the cartoon colors. Press Space to play or pause. Select a named control such as **Scout • look** in the Outliner, move to the desired frame and adjust its rotation. Insert a rotation keyframe, save, then check that moment again. Keep a backup before editing. This starter has keyframed objects. It does not turn an arbitrary drawing or prompt into a rig.

## 5. Request a moving preview

Once the pose looks right, ask for a preview or run the following command once.

```sh
node mode-c.mjs preview meadow
```

Blender draws the frames locally. FFmpeg turns them into a half-size MP4. Studio receives a separate editable cut. Use the project name printed by the command in place of `meadow-c001` below.

```sh
node check.mjs meadow-c001
node preview.mjs meadow-c001
```

Keep the preview running. In a second terminal in the same folder, run `node production.mjs verify meadow-c001`. Open the verified local Studio link. Check Scout’s hand, Pip’s jump and the landing. Studio can change the cut and add titles. Character poses and camera movement belong in Blender.

The preview uses one managed draft attempt, even on failure. A shorter test with `--seconds 1` also spends that attempt. A retry or another video requires a new explicit request and `--render-authorization` with the actual request. Stills are a cheaper way to experiment. Keep space for the scene copy and PNG frames in the private outbox.

## 6. Continue or finish

```sh
node mode-c.mjs status meadow
node editor.mjs coach meadow-c001
```

You can also say “Continue meadow and help me change Pip’s jump.” Status compares the saved scene with the last render. Editing the scene does not update an earlier cut. Preserve the old cut and request a new preview when ready.

A review cut cannot be exported directly. After reviewing the complete current scene, explicitly request a full-size Studio source. The helper uses `node mode-c.mjs finish meadow --render-authorization "ACTUAL REQUEST"` with your real request. That renders a separate full-resolution silent clip and creates a new cut. Reapply any edit decisions from the preview, check the new cut and use the [ordinary export workflow](README.md) only when ready. A full-size source and a finished edited export are separate decisions.

Use only trusted scenes you made yourself. The helper starts Blender offline with automatic script execution disabled. Keep the scene self-contained with packed textures, an active camera, EEVEE, 24 fps, frames 1 through at most 720, and the original wide or tall resolution. The helper renders the camera directly, skipping the sequencer and compositor. It does not include Blender audio or recover 3D objects from an MP4.
