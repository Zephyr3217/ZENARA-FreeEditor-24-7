# FreeEditor 24/7 editing options

Ask **“Show my editing options”** in the editor folder. You can pick just one control. Existing projects keep their own style, narration timing and export settings. Try the fictional Pencil Park and Button Bay examples in [INFORMATION](INFORMATION.md).

## Try these requests in chat

| Goal | What to say |
| --- | --- |
| Keyframes | “Push in slowly for 2 seconds, then ease back. Keep the subject centered.” |
| Layers | “At 00:04 add the alternate angle for 2 seconds, crop 8% from its left edge and put it in the upper right.” |
| Sound | “Keep voice at 100%, music at 15%, add the click on the cut and mute the camera sound.” |
| Text | “Use my supplied subtitles, put them above the HUD, and use my logo in the corner.” |
| Revisions | “List the open notes at 00:04–00:06 and which clips they affect. Leave the edit alone for now.” |
| References | “Check the pacing of the reference I supplied. Keep our own artwork and typography.” |
| Animation | “Continue my saved 3D episode with the same cast and camera.” |

## Find and add local media

Drop files into the existing inbox in File Explorer. Or open **Assets → This project** in the Studio preview and drop a media file there. For a file imported this way, ask to add the dropped filename as a layer, or use the command with `--from-studio`. The assistant can do the rest. The examples below run from the editor folder. Substitute an existing project name for `first-cut`.

```sh
node editor.mjs options
node editor.mjs find "S1E2 voiceover"
node editor.mjs find "mix" --project first-cut
node editor.mjs folders Series --kind voice --people "Ari,Sam" --episodes "S1E1,S1E2"
node editor.mjs add-media first-cut --source "Series/Footage/detail.mp4"
node editor.mjs add-media first-cut --source "lines.vtt"
node editor.mjs add-media first-cut --from-studio --source "logo.png"
node editor.mjs options first-cut
```

- `find` searches names and file types in the inbox. It lists up to ten recent matches. A voice search can include other audio. `--project` uses that project's source manifest to suggest a newer take only for one unambiguous file family. A partial search makes no recommendation.
- `folders` previews the paths. Add `--apply` to create missing directories. Choose `script`, `voice`, `character`, `reference`, `footage`, `music`, or `custom --custom "Props"`. Scripts and voiceovers accept a comma-separated episode list.
- `add-media` copies one local asset without overwriting an original. It reports the relative `file` to put in the plan. Identical files with the same extension reuse the copy. Import alone leaves the timeline alone.
- `options PROJECT` checks a generated plan and lists the edited timeline, source offsets, effective audio levels, notes and affected items. It flags custom projects for direct work in their own source.

## Example for a generated edit

In the private project's `plan.json`, add this `options` object alongside `clips`. This example needs a first clip named `clip-001` lasting at least three seconds. Keep `captions.enabled` false in the base plan. A supplied subtitle file or caption layer has its own timing.

```json
{
  "options": {
    "style": { "preset": "bold", "color": "#ffef95" },
    "captionLayout": { "y": 77, "width": 82 },
    "mix": { "source": 0.6, "music": 0.15, "voice": 1, "sfx": 0.35 },
    "shots": {
      "clip-001": {
        "effect": "warm", "dip": 0.35,
        "keys": [
          { "at": 0, "scale": 1 },
          { "at": 1.5, "scale": 1.1, "ease": "ease-out" },
          { "at": 3, "scale": 1, "ease": "smooth" }
        ]
      }
    },
    "layers": [
      { "id": "intro", "type": "caption", "text": "Day one", "start": 0.25, "end": 2, "move": "pop" }
    ],
    "notes": [
      { "at": 1.2, "end": 1.8, "text": "Check title clearance", "done": false }
    ]
  }
}
```

Add any of these objects to `options.layers` after substituting the returned asset paths. These examples assume a six-second cut and enough material at the selected offsets.

```json
[
  { "type": "video", "id": "detail", "file": "assets/detail.mp4", "start": 1, "end": 3, "offset": 4, "x": 74, "y": 26, "width": 40, "height": 40, "crop": { "left": 8 }, "fit": "cover", "move": "push-in" },
  { "type": "image", "id": "brand", "file": "assets/logo.png", "start": 0, "end": 6, "x": 10, "y": 9, "width": 12, "height": 12 },
  { "type": "audio", "role": "music", "file": "assets/bed.wav", "start": 0, "end": 6 },
  { "type": "audio", "role": "sfx", "file": "assets/click.wav", "start": 1, "end": 1.2, "level": 0.5 }
]
```

## Timing and controls

- **Cuts** use source seconds in `clips`. Trim ranges, reorder the array or split a range into two entries with distinct IDs. Review anchored layers and notes after changing a cut. `shots` uses those clip IDs.
- **Layers** use edited seconds for `start` and `end`. `offset` skips seconds in a video or sound file. Later layers sit above earlier layers. Base titles and labels stay on top. Check for overlapping text when combining these with captions. Use `x` and `y` for the center and `width` and `height` for the box, all as percentages of the canvas. `fit` accepts `contain` or `cover`. `crop` masks the indicated percent of each edge of the box.
- **Motion** uses either `move` or `keys`. Presets are `push-in`, `pull-out`, `pan-left`, `pan-right`, `rise`, `fade` and `pop`. Key times start at zero within a shot or layer and increase. Animate `x` and `y` offsets in canvas percent, `scale` as a factor, `rotation` in degrees and `opacity` from 0 to 1. The destination key can override `ease` with `linear`, `smooth`, `ease-in` or `ease-out`.
- **Color** accepts `effect` values `clean`, `mono`, `warm` and `cool` on shots, images and video. `dip` sets seconds to fade the picture from and to black at its edges. It can be at most half the shot length.
- **Mixer** multiplies a channel gain by each item’s `level`. Both range from 0 to 1. `source` affects the original sound only when preserved. Add an audio layer with `role` set to `voice`, `music`, `sfx` or `broll`. Video layers play silently. Add their file separately as audio if its sound is wanted. Check the mix by ear.
- **Branding and captions** support `clean`, `bold`, `cinema` or `mono` style presets, local `font` names, `color` and `background` in hex, `size` as a percentage of the short edge and a `handle`. Use a timed image layer for a logo. `options.subtitles` takes a UTF-8 SRT or WebVTT asset path. Import uses plain text and edited cue times. `captionLayout` sets the default box for imported and manual captions. A caption can override its position and style. Retain approved word-level caption tracks for projects that already use them.
- **Review notes** have `at`, an optional `end`, `text` and optional `done`. Notes stay in the private plan and history. They are never displayed in the picture or run as commands.

## Preview and continue

Run `node editor.mjs options first-cut` before composing. Use `node compose.mjs first-cut` once for a new generated cut. For a previously generated cut use `--revise` to preserve its previous files in `compositions/history`. Preserve custom HTML and staged 3D episodes in place. Their controls live in their own sources.

Run `node check.mjs first-cut` and start `node preview.mjs first-cut`. With Studio running, use `node production.mjs verify first-cut` in a second terminal. Check `previewVerified` and review the returned link. The managed handoff and export process stays in place. Previewing creates no MP4.

For other workflows see the [first edit guide](START-HERE.html), [layered stickman guide](MODE-B.md), [Blender scenes](MODE-C.md) and [reusable characters](CHARACTERS.md).
