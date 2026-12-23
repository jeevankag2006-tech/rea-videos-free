<div align="center">
  <img src="docs/brand/free-banner.svg" alt="REA Videos Free — analyze, plan, create" width="880">

  # REA Videos Free

  **Reverse-engineer video. Understand every shot. Build your own remake.**

  Local video intelligence • Open VIDEO.md reports • Credit-aware AI creation from Terminal

  ![License](https://img.shields.io/badge/license-Apache--2.0-blue) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![macOS](https://img.shields.io/badge/macOS-Apple%20Silicon-black) ![Output](https://img.shields.io/badge/output-VIDEO.md-6554c0)

  Maintained by **Jeevan V** · Community edition of [rea-video by JuneYaooo](https://github.com/JuneYaooo/rea-video)

  [Quickstart](#quickstart) · [Flow generation](#optional-flow-generation) · [Demos](demos/README.md) · [Mac setup](docs/MAC-SETUP.md) · [Contributing](CONTRIBUTING.md)
</div>

## What is it?

Reverse-engineer a video shot by shot: distinguish likely filmed, AI-generated and code-rendered footage; inspect editing, captions, sound and camera motion; export structured [VIDEO.md](https://videomd.github.io/videomd/) breakdowns and remake plans. This edition adds a practical macOS Terminal workflow for turning original story prompts into generated clips and assembling them into a finished video.

> **Free means open-source software and local analysis, not unlimited free cloud generation.** Optional AI providers have their own account access, subscription credits, pricing and usage limits. Production-method detection is probabilistic, not proof.

| Analyze | Plan | Create |
| --- | --- | --- |
| Shot detection and frame extraction | Model-aware remake plans | Optional Flow subscription generation |
| Camera, audio and visual forensics | Editable scene manifests | Credit caps and resumable clips |
| HTML/PDF reports and VIDEO.md | Original characters and story prompts | FFmpeg assembly to MP4 |

```mermaid
flowchart LR
  A[Input video] --> B[Local analysis]
  B --> C[HTML / VIDEO.md]
  C --> D[Review and original prompts]
  D --> E[Scene manifest]
  E --> F[Optional Flow generation]
  F --> G[FFmpeg final MP4]
```

## Quickstart

For macOS M1/M2/M3/M4 and later Apple Silicon, install [Homebrew](https://brew.sh) first. Open Terminal in the extracted repository:

```bash
bash scripts/setup_mac.sh
source .venv/bin/activate
rea-videos-free --help
```

Try the bundled **synthetic** clip (no cloud API key):

```bash
rea-videos-free decompose demos/synthetic-demo.mp4 -o out/demo --no-vlm --no-stems --no-asr --no-ocr --lang en
open out/demo/report.html
```

Analyze your own file:

```bash
VIDEO="$(osascript -e 'POSIX path of (choose file with prompt "Choose your video")')"
rea-videos-free decompose "$VIDEO" -o out/my-video --no-vlm --lang en
open out/my-video/report.html
```

On other platforms install Python 3.10+ and FFmpeg, create a virtual environment, then `python -m pip install -e .`. Original `rea-video` commands remain available for compatibility. See [detailed setup](docs/MAC-SETUP.md) for OCR, speech, Gemini vision, PDF and troubleshooting.

## Optional Flow generation

For users who already have eligible Google Flow credits: the optional [gflow-cli](https://github.com/ffroliva/gflow-cli) adapter uses a signed-in account. It is **unofficial**, not a Google API or a way to bypass provider restrictions. Review the third-party tool before installing. Official Flow in your browser is an alternative. No API key or separate Cloud billing is used for the subscription-credit workflow, provided your account has access.

```bash
bash scripts/setup_mac.sh --flow
source .venv/bin/activate
export PATH="$HOME/.local/bin:$PATH"
gflow auth login --browser chrome
gflow credits user
rea-flow plan examples/saas-bahu.json
```

Generate one test clip (consumes credits; review the cap):

```bash
rea-flow generate examples/saas-bahu.json --out out/family --first 1 --execute --budget 10
open out/family/scene_01.mp4
```

Then finish the original fictional 60-second Hindi family story:

```bash
rea-flow generate examples/saas-bahu.json --out out/family --execute --budget 60
rea-flow assemble examples/saas-bahu.json --out out/family --output-file ~/Desktop/Saas_Bahu_Final.mp4
```

The runner never submits a generation request unless `--execute` and an adequate `--budget` are provided. It enforces per-call `--max-credits` through the external CLI and stops on errors. Review pending jobs before resubmitting. Model availability, output quality, dialogue and live prices vary. The manifest is editable; no automatic conversion from arbitrary analysis to polished prompts is claimed.

### Included creative examples

| Example | Target duration | Manifest |
| --- | ---: | --- |
| Aloo patties frying test | 4 seconds | [smoke-test](examples/smoke-test.json) |
| Saas-Bahu family story (Hindi) | 60 seconds | [saas-bahu](examples/saas-bahu.json) |
| Aloo patties friendship story | 146 seconds | [aloo-patties](examples/aloo-patties.json) |

Actual maintainer-generated MP4s can be imported using [the demo importer](demos/README.md). The included synthetic clip is not a generated Flow demo.

## Project layout

```text
rea_video/          Upstream analysis engine + new Flow runner
examples/           Editable story manifests
scripts/            Mac setup, demo import and GitHub publishing
demos/              Synthetic example and maintainer demo instructions
docs/               Setup guide and upstream technical reference
tests/              Offline workflow tests
```

## Attribution and license

REA Videos Free is an independently maintained derivative of [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video), licensed under Apache 2.0. Original copyright and notices are preserved in [NOTICE](NOTICE) and [LICENSE](LICENSE). **Jeevan V** maintains this edition and its added Terminal/Flow workflow. It is not the original upstream repository or an official Google product. Upstream documentation is retained for reference in [README.upstream.md](README.upstream.md); its sample media is not bundled here and its popularity or service links are not claims about this edition.

Use only content you have permission to analyze, generate from and redistribute. See [security](SECURITY.md) and [contribution guidelines](CONTRIBUTING.md).
