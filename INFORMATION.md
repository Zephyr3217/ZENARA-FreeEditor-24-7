# FreeEditor 24/7 · INFORMATION

**ZENARA Studio 24/7 · V3** · [Open the offline guide](INFORMATION.html) · [Set up your first edit](START-HERE.html)

Say **“Open INFORMATION”** or **“Show my editing options”** in the editor workspace. You can also choose **Options** in the chat setup guide. Browse a topic, ask for an explanation or copy an example. None of these actions changes a project.

- **Editing a recording?** Start with [cuts and layers](#edit), [text](#text) or [sound](#audio).
- **Looking for an example?** Try [Pencil Park for 3D stickman animation](#stage) or [Button Bay for gameplay](#gameplay). Both are fictional demos.
- **Starting an animation?** Choose [Mode B](#mode-b) for layered drawings or [Mode C](#mode-c) for Blender scenes.

Project controls live in the edit plan or Studio. Custom techniques require scene work. Optional tools and reference packs depend on the installation. A hosted assistant may charge separately.

<a id="edit"></a>

## Cut, frame and layer a video

*Project controls*

- **Timeline** — Split, trim, reorder and join source ranges. Adjust pacing, move the start point in a source, insert B-roll, or stack video, images, captions and audio. Use a smaller layer for picture-in-picture.
- **Framing** — Position and resize by percentage, preserve proportions, fit the whole picture or fill the frame. Crop any edge independently.
- **Canvas** — Choose 16:9 landscape (1920 × 1080), 9:16 vertical (1080 × 1920) or 1:1 square (1080 × 1080). Custom compositions can specify dimensions and frame rate.
- **Spoken edits** — Use verified word timings to shorten dead air and identify false starts, mistakes, repeated takes and retakes. Preserve meaningful pauses. Supply a transcript or local timing data for this workflow.
- **Reference and pacing** — Study a supplied reference in sections up to 60 seconds. Choose the start, optional BPM, hook, order, must-show moments, transition intensity and ending.

> At 00:04, put the second clip in the upper right for two seconds. Crop 8% from its left edge and keep the main audio.

<a id="motion"></a>

## Keyframes and animation

*Project controls + custom motion*

- **Seven presets** — Push in, pull out, pan left, pan right, rise, fade and pop.
- **Keyframes** — Set horizontal and vertical position, scale, rotation and opacity at specific times within a shot or layer. Choose linear, smooth, ease in or ease out for each move.
- **Custom GSAP motion** — Build bounce, elastic movement, overshoot, squash and stretch, staggered entrances, camera moves, depth and parallax, paths and object transformations. Some paths require local plugins.
- **Advanced effects** — Animate masks, particles, kinetic type, SVG and Canvas illustrations. Use measured beats or local audio data to drive movement and captions.

> Push in to 110% over two seconds, ease out, then return to the original framing.

<a id="effects"></a>

## Transitions and color

*Project controls + custom effects*

- **Color** — Choose clean (original), warm, cool or monochrome. Set a dip to black at the edges of a shot, up to half its length. Custom styles can use CSS or shaders.
- **Scene changes** — Ask for a crossfade, fade to black, push slide, directional wipe, scale transition or color dip. Cinematic options include a focus pull, blur crossfade, zoom through, whip pan, overexposure and gravity drop.
- **Timing recipes** — Instant 0.15 s · Snappy 0.2 s · Smooth 0.4 s · Dramatic 0.5 s · Gentle 0.6 s · Luxe 0.7 s.
- **Custom shaders** — Examples include gravitational lens, domain warp, swirl vortex, cross-warp morph and thermal distortion. Check the effect on the target device. These require scene work.

> Use a gentle blur crossfade into the memory scene. Leave the rest of the cuts alone.

<a id="text"></a>

## Text, subtitles and branding

*Project controls + custom typography*

- **Styles** — Start with Clean, Bold, Cinema or Mono. Choose a local font, size, text color, background and placement. Fine-tune weight, line spacing, outlines, shadows, safe margins, borders and corner radius in the design.
- **Captions** — Enter timed text or import UTF-8 SRT or WebVTT cues. Set the caption width, height and center. Check wording, language and sync. Word-by-word animation needs word timings.
- **Titles and identity** — Use a logo image, social handle, watermark, animated title, lower third, opening card or ending card. Keep logos and subtitles clear of faces and gameplay.
- **Word highlighting** — Choose a base color and highlight the current word in a contrasting color. This effect requires word timings.

> Move my subtitles above the gameplay controls. Keep the logo in the upper right and leave the timing alone.

<a id="audio"></a>

## Sound design and the five-channel mixer

*Project controls*

- **Source** — Keep, lower or mute the original sound. Set different gains for individual shots.
- **Voice** — Place dialogue and narration at specific times. Align cues and scene changes with the speaking performance.
- **Character voices** — Choose the ElevenLabs plugin for guided online speech or Kokoro ONNX for a free local voice. Ask “Help me set up character voices.” Pick a voice once per character. FreeEditor keeps your choice in this media folder until you ask to change it. [Voice setup guide](VOICES.md)
- **Music** — Set a music bed, start time, source offset and level. Use the beat to guide visual timing.
- **SFX** — Time clicks, chimes, swishes, ambience and Foley to the action. Custom scenes can include stereo panning and synthesized cues.
- **B-roll** — Added video is silent by default. Add its audio separately when you want to hear it.
- **Levels** — Each channel and each clip has a gain from 0 to 1. A 50% clip on a 30% channel plays at 15%. Check peaks, gaps, sync and the actual mix by ear.

> Keep the voice at full level, set the music to 15% and place a soft click on the cut.

<a id="graphics"></a>

## Motion graphics library

*Reusable starting points*

- **406 card files** — The separate supported engine includes 106 Vox Explainer and 300 Kallaway draft resources. These assets are not bundled with FreeEditor. Check the chosen card, fonts, assets and timing for each project.
- **Uses** — Create statistics, documentary graphics, infographics, comparisons, labels, callouts, animated diagrams, section introductions, lower thirds, educational explainers, transparent overlays and full-screen graphics.
- **Design** — Reuse the approved style or adapt the palette, assets, typography and slots to fit the subject.

> Show the two figures side by side, highlight the difference and keep the speaker visible.

<a id="stage"></a>

## Pencil Park · 3D stickman

*Fictional demo · Requires an editable Three.js scene*

- **Editable scenes** — Use the scene source to adjust a character, prop or camera. The available movements depend on the rig. A finished video alone does not contain those controls.
- **Facial acting** — Direct blinks, eye direction, squints, wide eyes, eye sparkle, uneven brows, blush, sweat, smiles, smirks and reactions such as joy, surprise, embarrassment and concern.
- **Dialogue** — Align jaw opening, lip movement, rounded vowels and mouth width with each character’s recorded line.
- **Body and props** — Turn, nod and tilt the head. Lean, turn, lift, enter, exit and run. Adjust arms, elbows, palms, grips, knees, legs and feet. Coordinate multiple actors and their contact with objects.
- **Camera** — Plan wide, medium and close shots. Animate position, tracking, angle, roll, framing, focus distance, depth of field and background blur. Combine views or use split screen.
- **Environment** — Build homes, interiors, furniture, props and accessories with custom materials and procedural objects. Direct ambient and directional lighting, shadows, lit windows and timed light changes.
- **Music and Foley** — Time notes, jingles, chimes, strumming, taps, swishes, clicks and environmental sounds. Adjust stereo placement and align reactions to the voice track.

> In the Pencil Park example, have Dot spot a kite stuck in a tree. Pause for half a second, then lift one eyebrow. Keep the camera still.

<a id="mode-b"></a>

## Mode B · Layered stickman

*Optional Code Engine*

- **Editable drawings** — Work with character poses, separate props and image layers. List the layers of a shot, move one with its matching position keys, edit timing, or recover an earlier project file.
- **Sound and layout** — Attach narration, ambience or a premixed recording and caption text. Compose for landscape or portrait. Validate, inspect a still and review a linked sample before finishing.
- **B1** — Minimal hand-drawn is the included starter. Check the reference packs in your own installation.
- **B2–B4** — The bridge accepts colorful watercolor (B2), retro TV silhouettes (B3) and dark comic storytelling (B4). Some installations lack the complete reference packs. Supply the required artwork and references for those looks.
- **Other profiles** — The upstream style guide mentions B5 through B10. The current bridge accepts B1 through B4 only.

> Show the layers in shot one. Move only the light bulb 40 units right and keep the presenter in place.

<a id="mode-c"></a>

## Mode C · Blender and characters

*Optional Blender installation*

- **Character library** — Start with a stickman, chicken or robot, or import a trusted, self-contained .blend model. Save your character with front and side reference views. Give variants separate names.
- **Looks and motion** — The chicken and robot come in mango, berry and mint. Keep the original motion, add a hop or add a turn. A parent motion moves the whole model. Articulated acting requires a suitable rig.
- **Blender scene** — Edit poses, keyframes, rigs, modeling, materials, lighting, props, environments and the camera in the scene file. The helper uses EEVEE at 24 fps, up to 720 frames (30 seconds) in landscape or portrait.
- **Review and finishing** — Check stills before requesting a moving preview. A half-size preview uses a draft attempt. After a complete review, a separately authorized full-size render makes a silent Studio source. Reapply the cut, titles and sound before final delivery.
- **Installation check** — Check your Blender installation by previewing a still. The Blender character library starts empty until you save or import a design.

> Check my saved characters first. Reuse the chosen model and show a still at the top of a jump before making any video.

<a id="skills"></a>

## Editing skills and project management

*Chat and local tools*

- **Creative direction** — Ask for storytelling, short-form editing, scripted pacing, cinematic intros, motion showreels, talking-head visuals, narration-led scene planning, gameplay explanations, reference analysis and targeted corrections.
- **Media library** — Search by filename, episode and media type. Locate voiceovers or a newer take from a previous project. Organize scripts, voiceovers, footage, characters, music, references and custom folders. Reuse approved assets.
- **Import** — Drop media into Studio’s Assets panel or use the inbox. Add a working copy, then choose its placement. Importing a file alone leaves the timeline unchanged.
- **Review** — Add a note at a timestamp or across a range, see affected shots and layers, and track open and resolved notes. Save checkpoints, resume or hand off a project, and preserve earlier generated compositions.
- **Delivery** — Preview in Studio. Check the actual project, assets, duration, forward and backward seeking, audio and output quality. Draft, standard and high quality are available. The workflow keeps one planned draft and requires explicit approval for final export.

> List the open notes from 00:04 to 00:06 and the layers they affect. Leave the edit unchanged.

<a id="gameplay"></a>

## Button Bay · Gameplay editing

*Fictional demo · Use your own footage*

- **Creative direction** — Start with the finish of a boat race, then cut back to the turn that decided it. Add a short title to mark the replay.
- **Gameplay** — Keep the lap counter and timer in frame. Use a second layer for a close-up of the steering input, then return to the full race.
- **Timing and style** — Time the close-up to the turn. Lower the music under the commentary and bring it back as the boat crosses the line.

> In the Button Bay example, replay the last turn once. Add a “Final lap” title and leave the timer visible.

## More guides

[Plan examples](EDIT-OPTIONS.md) · [Mode B](MODE-B.md) · [Mode C](MODE-C.md) · [Characters](CHARACTERS.md) · [Practice examples](EXAMPLES.md)

## Credits

ZENARA Studio 24/7 is the local preview branding used by FreeEditor. The underlying Studio and video engine are HyperFrames.

- [HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen and contributors — Studio preview and HTML video engine
- [Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit/tree/10511e5af86fc47756ea89803b397422e2d89284) by Nate Herk and contributors — Editing skills, style cards and reference analysis
- [Stickman Video Director](https://github.com/doorlessai/stickman-video-director/tree/ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a) by Doorless AI and contributors — Optional Mode B engine
- [Three.js](https://github.com/mrdoob/three.js) by Three.js contributors — Custom 3D web stages
- [GSAP](https://github.com/greensock/GSAP) by GreenSock and contributors — Timeline animation
- [FFmpeg](https://ffmpeg.org/) by FFmpeg contributors — Local media processing
- [Blender](https://www.blender.org/) by Blender Foundation and contributors — Editable 3D scenes

See [third-party notices](THIRD-PARTY-NOTICES.md) for sources and license information.
