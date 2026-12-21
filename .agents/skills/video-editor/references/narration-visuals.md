# Narration-led visual direction

Use this on new narration-led productions. Briefly identify what the viewer must understand in each meaningful passage using the supplied script, approved timing or verified listening. Group neighboring lines when they share a visual job. Reuse existing word anchors and the current project template. Mark approximate timings honestly and use verified anchors for word-synchronized effects. A title or subtitle can reinforce the passage. Give the viewer concrete explanatory visuals when words alone underserve it.

Build the visual sequence inside the existing editing step. For each passage decide what must be shown, whether evidence requires authentic footage, which approved assets can help, and whether a custom illustration would teach it more clearly. Treat Director's Notes as direction and honor explicit limits. Match movement to the subject and pace. Keep a sincere hold for serious material and place effects at changes in meaning, narration beats or verified audio accents. Diagram factual relationships using supplied facts. Label invented visual analogies as illustrative and keep authentic gameplay proof in place for recorded claims.

If narration is the only supplied source, start the existing project command with `node editor.mjs new SLUG --source ABS-VOICE --narrated`. It copies the voiceover and prepares the project without assuming footage. Author the composition in `index.html` using the local voiceover and project canvas.

## Implement original motion in the existing composition

Use HyperFrames and a registered paused GSAP timeline. Sketch the essential SVG, DOM layout or canvas scene with intentional hierarchy. Then sequence an anticipation, action, consequence and readable hold. Suitable techniques include SVG paths, clip-path masks, matched-path morphs, counters, assembly and disassembly, staggered objects, camera depth and layered parallax. Use audio timing for motion accents, keep appropriate safe areas and reserve high intensity for useful moments. For complex choreography, route an affirmative advanced-motion description to load the existing Herk motion-showreel guidance. Localize only selected assets, GSAP and any needed helpers.

Optional `assets/procedural-motion.js` supplies seeded randomness and time-derived canvas bursts. The host authors scene-specific SVG/HTML/Canvas/GSAP freely. Drive procedural drawing from current tween progress so backward and out-of-order seeking reproduce the frame. Keep focal images eagerly decoded and persistent where transitions need them. Inspect important hold and transition frames. A static focal point may be purposeful.

## Keep the visual coverage record small

Write project-local `creative-plan.json` alongside the edit. Use output timeline seconds. This is machine-checkable editorial metadata, with no separate user review stage.

```json
{
  "schemaVersion": 1,
  "compositionId": "main",
  "duration": 5,
  "narration": [
    { "id": "routing", "start": 0, "end": 4, "goal": "Show how one input is distributed to three paths." }
  ],
  "scenes": [
    { "id": "flow", "start": 0, "end": 4, "kind": "procedural", "visual": "Pulse travels through a divider to three destinations.", "supports": ["routing"], "focus": ["distribution-diagram"], "at": 3.2 },
    { "id": "pause", "start": 4, "end": 5, "kind": "pause", "visual": "Quiet hold", "reason": "Closing beat after narration." }
  ]
}
```

- Kinds are `footage`, `asset`, `procedural`, `illustrative`, and `pause`. Define one primary scene at a time across the timeline and choreograph transitions inside those windows. `focus` lists up to four element IDs expected visible at `at` or 70% through the scene. Test foreground elements, not backgrounds. Set a pause reason for intentional silence, fade or negative space.
- Set a narration beat's `requiresAuthentic` when a claim needs proof. Cite the source and range in a supporting footage scene's `evidence` and declare local files in `assets`. Add `sourceRange` when repetition should distinguish footage ranges. Record `holdReason` for intentional long or repeated treatments.
- Declare every significant visual dependency as a project-local asset. Use the same plan and assets in the editing checkpoint. Reuse still valid decisions on targeted revisions.

## Check before the one draft

Run `node check.mjs PROJECT` and `node production.mjs coverage PROJECT --sample` once after authoring. Static coverage runs also on managed exports when the plan exists. Browser sampling examines at most 12 representative non-pause hero moments in one local browser. Inspect high-risk unsampled boundaries directly in the existing preview. Repair only identified problems within a bounded pre-render pass. Use the result to decide between genuine footage, approved asset reuse or original motion. Preserve facts when no authentic evidence is available by revising or qualifying unsupported claims. Do not add filler.

Coverage proves declared intervals, file existence and sampled focal visibility. The host still judges relevance, visual density, readability, occlusion, intentional overlap, animation timing and whether the recorded footage proves the claim. Browser sampling is separate from actual encoded media QC. Leave the one-draft and explicit additional export authorization rules in force.

## Reuse prior project assets when authorized

Use a focused catalog under the media root. Add entries from already inspected material with `id`, media-root-relative `path`, `sha256`, relevant `tags`, `kind` (source, asset or excerpt), `approved: true` and `clean: true` after checking relevance and clearance. The enclosing record is `{"schemaVersion":1,"assets":[...]}`. Never mark obsolete or conflicting graphics, watermarked or narrated exports, or unapproved materials clean. Use the original source whenever equally relevant. The catalog is an index of explicit approvals, not a recursive media inventory.

Use `node production.mjs assets PROJECT --catalog PATH --query "specific subject"` to show at most eight catalog matches. Catalog paths are relative to the media root or absolute inside it. Then `node production.mjs reuse PROJECT --catalog PATH --id ID [--name FILE]` verifies the original SHA256 and makes a collision-safe project-local copy or reuses an identical copy. Recheck content and source ranges before using it as evidence. An absent match simply moves the host to an appropriate current source or original scene. Do not reanalyze the library or edit a previous project.
