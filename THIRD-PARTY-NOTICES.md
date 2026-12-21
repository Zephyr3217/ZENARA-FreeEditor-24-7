# Third-party components

The distribution contains editor helpers, workflow instructions and the local walkthrough. Third-party tools are obtained separately and remain subject to their own terms.

- [Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit/tree/10511e5af86fc47756ea89803b397422e2d89284) by Nate Herk, MIT license. FreeEditor checks this exact commit. Its engine dependencies include HyperFrames, GSAP, Playwright and Puppeteer. Review the included notices and licenses in that installation.
- [Node.js](https://nodejs.org/), [Git](https://git-scm.com/), [FFmpeg and FFprobe](https://ffmpeg.org/) and [Chrome Headless Shell](https://googlechromelabs.github.io/chrome-for-testing/) are separate tools. Check the terms of the actual builds you choose.
- The composer copies a local GSAP file into generated projects. Check redistribution terms before sharing a project or its dependencies. Use media and fonts you have permission to use.

## Optional animation

[Stickman Video Director](https://github.com/doorlessai/stickman-video-director/tree/ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a) by the Stickman Video Director contributors is a separate MIT-licensed project. See [its license](https://github.com/doorlessai/stickman-video-director/blob/ce5dc9791ab2d139cf0c1084d76a65dd8c6ddd4a/LICENSE) and asset-specific attribution files. The adapter calls the installed runtime. No upstream scripts, fonts, artwork, recordings or npm dependencies are shipped here. Check rights for each asset before using or redistributing it. Keep the required copyright and license notices with any upstream material you redistribute.

Mode C calls a separately installed [Blender](https://www.blender.org/) executable with its bundled Python. See [Blender licensing](https://www.blender.org/about/license/). This package includes original scene-building code. It contains no Blender executable, example blend files or third-party character models.

## Optional team tools

The bundled Orchestra 1.2 scheduler uses the [Python](https://www.python.org/) standard library. Python itself, third-party assistant applications, model weights, accounts and worker executables are separate. Check availability, costs and data handling with the service you select before enabling a worker.

These notices do not grant a license to the FreeEditor source.

## Studio preview

[HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen and contributors powers the preview, timeline and HTML video engine. The verified kit uses HyperFrames 0.7.109 under the [Apache License 2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE). The separate Herk installation includes `licenses/HYPERFRAMES-LICENSE` and its own notices.

FreeEditor applies the ZENARA Studio 24/7 name, icon and tab title in memory when starting its local preview. It preserves the installed engine, original notices and project files. This local branding is independent of HeyGen. The preview logo tooltip identifies HyperFrames and the upstream repository.

Concept research: https://github.com/calesthio/OpenMontage at 195eab24478dc9363326aec437aefc3701635ddf. The recorded source assessment identifies AGPL-3.0. The owned v2 helpers implement checkpointing, routing and quality validation independently in JavaScript; no OpenMontage source is vendored, imported or linked. This notice does not relicense OpenMontage or grant rights to its code. Review its actual license before any future direct reuse. No OpenMontage installation is required.

[More credits](CREDITS.md) · [Public edition terms](LICENSE)
