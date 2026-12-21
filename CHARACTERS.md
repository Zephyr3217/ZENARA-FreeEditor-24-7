# Your 3D character library

For dialogue, [choose a voice for each character](VOICES.md). The saved choice stays separate from the Blender model.

Make a character once and give it a different performance in each video. FreeEditor keeps the model, its default picture and a side view together in your private media folder. You can start without an external image.

## 1. Ask in chat

Open the extracted FreeEditor folder in your coding assistant and say

> idk what to do. I want my own 3D character.

The assistant checks your setup and looks for saved characters before creating anything. Describe what makes yours recognizable, such as the silhouette, face, colors or outfit. If there’s a match, the assistant can show its picture. For a new design, it should save the model and both reference stills as part of creation.

You can also follow these commands in the editor folder. Complete [Studio setup](README.md) first. [Mode C](MODE-C.md) uses a separate local Blender installation for 3D work. The list and saved references work without running Blender.

```sh
node mode-c.mjs doctor
node mode-c.mjs characters
```

An empty list is normal on a first visit. Choose a short lowercase name with letters, digits or hyphens. Keep it for your next video.

## 2. Save one design

For an easy first character, try this waving robot. Use a fresh name or go straight to step 3 if it already exists.

```sh
node mode-c.mjs save-character blossom --design robot --color berry
```

The built-in designs are `robot`, `scout` and `pip`. The robot and chicken come in `mango`, `mint` or `berry`. The meadow starter also saves its own Scout and Pip automatically on first use. Their names begin with `starter-`. The initial save takes longer while Blender makes reference stills.

**For your own design**, give the assistant a description or a reference you can use. It can help model the character locally in Blender if it has the right tools. Custom modeling is a separate creative step. A photo alone cannot supply a complete mesh, a back view or an animation rig.

If you have a model already, put a trusted, self-contained file such as `My character.blend` in your media inbox. Keep a backup. Use a different name from the example above.

```sh
node mode-c.mjs save-character comet --from "My character.blend"
```

Use a character-only scene with one view layer, visible mesh or curve geometry, packed textures and no external links, scripts, movies or sound. Pose the character facing the front camera on frame 1, with Z up and the face towards negative Y. Remove scenery from the input copy. FreeEditor preserves the inbox original and prepares a separate EEVEE copy with a standard camera, lighting and background. Complex constraints, materials, drivers and procedural rigs may need manual work. Inspect both views before continuing.

## 3. Check the default picture

```sh
node mode-c.mjs character blossom
```

Open the returned `image` and `side` files or ask your assistant to show them. Each character has a private folder like this one.

```text
Characters/
  blossom/
    character.blend
    default.png
    side.png
    character.json
    expressions/
    animations/
```

The two PNGs are 768 × 768. The JSON record identifies the saved files and checks them for changes. The last two folders are for your own additional poses and motion studies. They start empty. Keep this folder together. Save a new look under a different name, such as `blossom-winter`. If a file is damaged or changed, the editor stops reuse. Restore a backup or save a new variant from a separate model.

## 4. Give the same character a new performance

> Use Blossom in a new video. Keep the same face, colors and proportions. Have Blossom jump and wave.

```sh
node mode-c.mjs start hello --character blossom --motion hop
node mode-c.mjs frame hello --at 1.38
```

For a second, vertical video, reuse the saved character with a turn.

```sh
node mode-c.mjs start spin --character blossom --motion turn --format 9:16
node mode-c.mjs frame spin --at 0.83
```

Each command creates a separate editable `mode-c` scene in the media folder. Choose `original` to retain the saved animation, `hop` to add a jump or `turn` for one rotation. The examples start with three seconds at 24 fps. The added motion uses a parent control. It does not change the model or give a static model moving limbs. For further animation, edit the project's `scene.blend`. The library design stays intact.

## 5. Return later

Say “Continue hello with the same character.” The assistant checks `node mode-c.mjs status hello` for the cast and last review. Use the [Mode C preview steps](MODE-C.md) when you want a video. Saving a character and checking stills use no video draft attempts. Earlier projects keep their own scenes. A new library design does not replace an existing scene.

Setup creates `Characters` alongside `inbox`. Older installations create it on the first save. Keep using the same private media folder between sessions. Only share the clean editor ZIP. Your library, drafts and settings belong to you.
