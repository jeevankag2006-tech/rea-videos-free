[![Trendshift](https://img.shields.io/badge/Trendshift-View%20Repository-635BFF?style=for-the-badge)](https://trendshift.io/repositories/430993)

<div align="center">
  <img src="docs/brand/free-banner.svg" width="1000" alt="REA Videos Free — terminal-first video intelligence" />

  <h1>REA Videos Free</h1>

  <p><strong>Understand how a video was made. Turn that understanding into your next creation.</strong></p>
  <p>Shot-by-shot reverse engineering · Open VIDEO.md reports · Credit-aware AI video generation</p>

  <a href="https://github.com/jeevankag2006-tech/rea-videos-free/actions/workflows/check.yml"><img src="https://github.com/jeevankag2006-tech/rea-videos-free/actions/workflows/check.yml/badge.svg" alt="Offline checks" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-2563eb" alt="Apache 2.0 license" /></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+" /></a>
  <a href="docs/MAC-SETUP.md"><img src="https://img.shields.io/badge/macOS-Apple_Silicon-111827?logo=apple&logoColor=white" alt="Apple Silicon setup" /></a>
  <a href="docs/en/videomd.md"><img src="https://img.shields.io/badge/Format-VIDEO.md-7655C3" alt="VIDEO.md format" /></a>
  <br />
  <a href="https://github.com/jeevankag2006-tech/rea-videos-free/stargazers"><img src="https://img.shields.io/github/stars/jeevankag2006-tech/rea-videos-free?style=flat&label=Stars" alt="GitHub stars" /></a>
  <a href="https://github.com/jeevankag2006-tech/rea-videos-free/forks"><img src="https://img.shields.io/github/forks/jeevankag2006-tech/rea-videos-free?style=flat&label=Forks" alt="GitHub forks" /></a>
  <a href="https://github.com/jeevankag2006-tech/rea-videos-free/issues"><img src="https://img.shields.io/github/issues/jeevankag2006-tech/rea-videos-free?label=Issues" alt="Open issues" /></a>
  <a href="https://github.com/jeevankag2006-tech/rea-videos-free/commits/main/"><img src="https://img.shields.io/github/last-commit/jeevankag2006-tech/rea-videos-free?label=Last%20commit" alt="Last commit" /></a>

  <p><strong>Maintained by <a href="https://github.com/jeevankag2006-tech">Jeevan V</a></strong></p>
  <p><a href="#demo-gallery">Demo gallery</a> · <a href="#quickstart">Quickstart</a> · <a href="#google-flow-generation">Generate a video</a> · <a href="#architecture">Architecture</a> · <a href="#documentation">Documentation</a></p>

  <!-- Recognition: insert a verified Trendshift embed for THIS repository here only after Trendshift lists it and provides its own badge. Never copy another repository's ranking. -->
</div>

---

## Overview

REA Videos Free is a terminal-first toolkit for **video reverse engineering, structured production analysis and AI-assisted video creation**. It breaks an input video into shots, examines visual and audio evidence, estimates how footage was produced, and exports both a human-readable report and an open, model-readable VIDEO.md package.

The community edition adds an Apple Silicon setup, editable story manifests, an optional Google Flow subscription workflow, credit-limited sequential generation, and FFmpeg assembly. Instead of leaving creators with a report alone, it provides a practical path from an idea to a new MP4.

> [!IMPORTANT]
> **Free refers to the open-source software and local analysis.** Optional cloud services have account requirements, quotas and prices. Eligible Google Flow subscription credits can be used through the optional third-party CLI; this is not unlimited free generation. Production-method labels are estimates, not proof that a video is AI-generated.

## Demo gallery

Real maintainer-generated clips from the Terminal workflow. Select a preview or a video link to view the MP4 on GitHub. Animated previews are shortened excerpts; the linked videos contain the full published outputs and audio.

<!-- DEMO_GALLERY_START -->
<table>
  <tr>
    <td align="center" valign="top"><a href="demos/Aloo_Patties_AI.mp4"><img src="demos/previews/Aloo_Patties_AI.gif" width="180" alt="Aloo Patties · First AI test preview" /></a><br /><strong>Aloo Patties · First AI test</strong><br /><sub>4s · MP4</sub><br /><a href="demos/Aloo_Patties_AI.mp4">Watch full video</a> · <a href="examples/smoke-test.json">4-second plan</a></td>
    <td align="center" valign="top"><a href="demos/Final_AI_Video.mp4"><img src="demos/previews/Final_AI_Video.gif" width="180" alt="Aloo Patties · Friendship story preview" /></a><br /><strong>Aloo Patties · Friendship story</strong><br /><sub>2m 26s · MP4</sub><br /><a href="demos/Final_AI_Video.mp4">Watch full video</a> · <a href="examples/aloo-patties.json">146-second plan</a></td>
    <td align="center" valign="top"><a href="demos/Saas_Bahu_Final.mp4"><img src="demos/previews/Saas_Bahu_Final.gif" width="180" alt="Saas-Bahu · Hindi family story preview" /></a><br /><strong>Saas-Bahu · Hindi family story</strong><br /><sub>1m 00s · MP4</sub><br /><a href="demos/Saas_Bahu_Final.mp4">Watch full video</a> · <a href="examples/saas-bahu.json">60-second plan</a></td>
  </tr>
</table>
<!-- DEMO_GALLERY_END -->

For a small, reproducible input that does not require any cloud credits, use the bundled [synthetic test video](demos/synthetic-demo.mp4). This is a locally rendered test asset, not an AI-generated result. See the [demo gallery notes](demos/README.md) for importing your own authorized content.

## Capabilities

| Analyze | Plan | Create |
| :--- | :--- | :--- |
| Shot boundaries, transitions and keyframes | Production-method estimates and evidence | Original text-to-video scenes with optional Flow |
| Camera movement, framing and visual features | Editable scene prompts and model-aware remake plans | Explicit per-request credit caps and a batch budget |
| Metadata and source clues | Human or vision-model review of uncertain shots | Resume completed clips without regenerating them |
| Audio, speech, music, captions and overlays | Structured shot timeline and asset requirements | Normalize and assemble MP4s with FFmpeg |
| HTML, PDF, JSON and VIDEO.md reports | Reusable story manifests | Vertical 9:16 short-form video workflow |

**Typical use cases:** studying editing and cinematography, documenting production workflows, exploring video provenance, developing original short-film concepts, and preparing structured context for AI coding agents.

## Quickstart

### 1. Install on macOS

The included installer targets Apple Silicon Macs and uses Python 3.12. Install [Homebrew](https://brew.sh/) first if it is not already available. Other platforms can install the Python package and FFmpeg manually; the Mac-specific setup and browser commands are not portable.

```bash
git clone https://github.com/jeevankag2006-tech/rea-videos-free.git
cd rea-videos-free
bash scripts/setup_mac.sh
source .venv/bin/activate
rea-videos-free --help
```

### 2. Run a local analysis (no API key)

```bash
rea-videos-free decompose demos/synthetic-demo.mp4 \
  -o out/demo --no-vlm --no-stems --no-asr --no-ocr --lang en
open out/demo/report.html
```

### 3. Analyze your own video

```bash
VIDEO="$(osascript -e 'POSIX path of (choose file with prompt "Choose a video")')"
rea-videos-free decompose "$VIDEO" -o out/my-video --no-vlm --lang en
open out/my-video/report.html
```

The original `rea-video` entry point remains available for compatibility. See the [complete macOS guide](docs/MAC-SETUP.md) for optional OCR, local speech recognition, PDF export and troubleshooting. First-time model downloads can require internet access.

## Google Flow generation

This optional workflow is intended for users who have access to Google Flow and available credits, including eligible Google AI subscription accounts. It uses [gflow-cli](https://github.com/ffroliva/gflow-cli), an independently maintained, unofficial third-party CLI. It is not a Google-supported API, and availability can change. Review its source, permissions and applicable service terms before signing in. The official [Flow website](https://flow.google/) remains an alternative.

### Install and connect once

```bash
bash scripts/setup_mac.sh --flow
source .venv/bin/activate
export PATH="$HOME/.local/bin:$PATH"
gflow auth login --browser chrome
gflow auth status
gflow credits user
gflow models list
```

For the existing subscription-credit route, this setup uses the signed-in Flow account, not `GEMINI_API_KEY` or separate Google Cloud API billing. Never share session cookies or credentials. Login, model selection and credit availability depend on your account.

### Generate a four-second test

```bash
# Dry run: no generation requests and no credits spent.
rea-flow plan examples/smoke-test.json

# Explicitly authorize a credit-consuming request, capped at 5 credits.
rea-flow generate examples/smoke-test.json \
  --out out/test --execute --budget 5
open out/test/scene_01.mp4
```

### Create a 60-second Hindi family story

```bash
# Inspect all six 10-second scenes before spending credits.
rea-flow plan examples/saas-bahu.json

# Generate and review the opening clip first.
rea-flow generate examples/saas-bahu.json \
  --out out/family --first 1 --execute --budget 10
open out/family/scene_01.mp4

# Generate remaining clips; completed files are skipped.
rea-flow generate examples/saas-bahu.json \
  --out out/family --execute --budget 60

# Assemble the finished video locally.
rea-flow assemble examples/saas-bahu.json \
  --out out/family --output-file "$HOME/Desktop/Saas_Bahu_Final.mp4"
open "$HOME/Desktop/Saas_Bahu_Final.mp4"
```

For the longer cooking story, use [examples/aloo-patties.json](examples/aloo-patties.json), a separate output directory and its documented 146-credit manifest cap. These caps authorize a maximum per-request total for the selected manifest, not a guarantee of actual pricing. Check the current provider quote and your balance first.

<details>
<summary><strong>Direct gflow command used for the initial food-video test</strong></summary>

```bash
mkdir -p ~/Desktop/AI_Videos
cd ~/Desktop/AI_Videos

gflow video t2v \
  "Cinematic close-up of golden aloo patties frying in an Indian kitchen, natural light, realistic food photography" \
  --model omni-1.2-flash --aspect 9:16 \
  --duration 4 --resolution 360p --max-credits 5
```

This is the maintainer-reported successful Mac M2 workflow. The provider returns an output path; use that path to play the downloaded clip. Check `gflow video t2v --help` if CLI options change.

</details>

## Bring your own story

A manifest is ordinary JSON. Define the shared character/style instructions and an ordered list of scenes. Each scene has its own prompt, target duration and maximum credit authorization.

```json
{
  "style": "Vertical 9:16 cinematic Hindi family drama. Original fictional adult characters, consistent clothing and warm lighting.",
  "scenes": [
    {
      "duration": 10,
      "prompt": "A young woman struggles to make rotis. Her mother-in-law smiles and offers to help.",
      "max_credits": 10
    },
    {
      "duration": 10,
      "prompt": "They cook together, laugh and share a warm family meal.",
      "max_credits": 10
    }
  ]
}
```

Save as `my-story.json`, then run `rea-flow plan my-story.json`. To generate, choose a new output directory and supply `--execute --budget` only after reviewing the requested credit caps. The currently bundled runner targets Omni Flash, 9:16 and 360p by default (720p is selectable if the provider supports the request and your manifest caps cover the quote).

> [!NOTE]
> Character appearance, voice, dialogue, camera continuity and actual generated clip length can vary. Review the scenes before assembly. The runner does not automatically transform every arbitrary analysis report into a finished creative script; edit or write a new manifest first.

## Optional Gemini vision analysis

Local analysis works without a developer API key. For additional visual reasoning, use a separately configured Gemini API project and an eligible model. A consumer Gemini/Google AI subscription does not automatically enable paid developer API calls.

```bash
# macOS default Zsh: enter the key without displaying it.
read -rs 'GEMINI_API_KEY?Gemini API key: '
export GEMINI_API_KEY
echo
rea-videos-free decompose "$VIDEO" -o out/vision --vlm --lang en
```

Obtain your key in [Google AI Studio](https://aistudio.google.com/apikey). Never commit it to Git. See [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) and [rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) for current limits. An HTTP 429 is a quota/rate restriction, not a Mac installation error; HTTP 503 indicates a service availability problem. A partial vision pass may still leave a usable local report with unresolved shots.

## Architecture

```mermaid
flowchart TD
    A[Input video] --> B[FFmpeg and local visual / audio features]
    B --> C[Shot boundaries and evidence]
    C --> D[Production-method estimates]
    V[Optional Gemini vision / human review] -.-> D
    D --> E[HTML report and VIDEO.md package]
    D --> F[Model-aware remake plan]
    E --> G[Creator reviews evidence and writes original prompts]
    F --> G
    G --> H[Editable JSON scene manifest]
    H --> I[rea-flow dry run and credit authorization]
    I --> J[Optional gflow-cli / Flow generation]
    J --> K[Saved per-scene clips]
    K --> L[FFmpeg normalization and assembly]
    L --> M[Final MP4]
```

| Component | Responsibility |
| :--- | :--- |
| `rea_video/` | Core analysis, classification, report generation and remake tooling |
| `rea_video/free_cli.py` | Branded CLI and compatibility entry point |
| `rea_video/flow_workflow.py` | Manifest validation, credit-aware orchestration, resume and assembly |
| `rea_video/capabilities/` | Model and generation-route metadata |
| `skills/rea-video/` | Agent-oriented upstream skill instructions |
| `examples/` | Original, editable scene manifests |
| `demos/` | Published videos, preview assets and synthetic input |
| `scripts/` | macOS setup, demo importing and repository publication |
| `tests/` | Offline workflow verification |

## The VIDEO.md package

The output directory separates the readable summary from detailed machine-readable evidence. Actual artifacts depend on the input and enabled analysis features.

```text
out/my-video/
├── VIDEO.md            # Open model-readable overview and file map
├── report.html         # Human-readable analysis
├── report.pdf          # Optional PDF export
├── breakdown.json      # Structured analysis, evidence and remake data
├── storyboard.jpg      # Shot overview
├── shots/              # Extracted frames
├── video/              # Topic files, timeline and per-shot Markdown
├── stems/              # Optional separated audio
├── packaging/         # Optional text and overlay data
└── remake/            # Optional planning references and jobs
```

Read the [VIDEO.md format documentation](docs/en/videomd.md) and the [open format specification](https://github.com/videomd/videomd). For a PDF, run `rea-videos-free pdf out/my-video` with a supported local browser installed.

## Command reference

| Command | What it does |
| :--- | :--- |
| `rea-videos-free --help` | List the available analysis commands |
| `rea-videos-free probe video.mp4` | Inspect metadata and source clues |
| `rea-videos-free decompose video.mp4 -o out/video --lang en` | Create a shot-by-shot breakdown |
| `rea-videos-free summary out/video/breakdown.json` | Print a compact analysis |
| `rea-videos-free review out/video` | Prepare review tasks for uncertain shots |
| `rea-videos-free models` | List models in the capability map |
| `rea-videos-free pdf out/video` | Export an existing HTML report as PDF |
| `rea-flow plan examples/saas-bahu.json` | Preview a scene manifest without submitting jobs |
| `rea-flow generate --help` | Review generation, budget and resume options |
| `rea-flow assemble --help` | Review MP4 assembly options |

The inherited Capsule Cinema integration is a separate optional backend; provider APIs, generation costs and model compatibility are not identical to the Flow workflow. See [integration notes](docs/en/capsule-cinema.md).

## Troubleshooting

| Issue | Resolution |
| :--- | :--- |
| `rea-videos-free: command not found` | Activate `.venv` from the repository root or rerun the installer. |
| `gflow: command not found` | Install the optional Flow adapter and add `$HOME/.local/bin` to PATH. |
| Gemini HTTP 429 / 503 | Review the API quota, billing or availability; avoid blind retries. |
| Flow login / model unavailable | Check the official Flow website and `gflow auth status` / `gflow models list`. |
| Credit cap rejected | Review live price and remaining balance before changing the cap. |
| Pending job after interruption | Inspect Flow and the saved job directory before retrying. A job may already have consumed credits. |
| Existing assembly output | Choose a new `--output-file`; the runner refuses to overwrite an existing final MP4. |
| Inconsistent actors or speech | Improve scene prompts, review the generated clips and regenerate only intentionally. |

## Documentation

| Guide | Description |
| :--- | :--- |
| [macOS setup](docs/MAC-SETUP.md) | Installation, local analysis, Gemini and Flow |
| [CLI reference](docs/en/cli.md) | Inherited analysis and remake commands |
| [Detection method](docs/en/decompose.md) | Signals, shot classification and uncertainty |
| [VIDEO.md](docs/en/videomd.md) | Report structure and interoperable format |
| [Remake guide](docs/en/replicate.md) | Inherited recreation workflow |
| [Verification](docs/VERIFICATION.md) | What was tested and what remains unverified |
| [Changelog](CHANGELOG.md) | Edition changes |

## Development and verification

```bash
python -m pip install -e '.[dev]'
python -m compileall -q rea_video
python -m unittest discover -s tests -v
python -m rea_video.flow_workflow plan examples/saas-bahu.json
```

GitHub Actions runs offline checks without logging into Flow or spending credits. Initial packaging verified eight unit tests, a manifest dry run and FFmpeg assembly with a synthetic clip. The maintainer separately reported a successful four-second Flow generation on a Mac M2. Full upstream end-to-end analysis and live generation through every new manifest were not verified during packaging. See [verification notes](docs/VERIFICATION.md) for the exact scope.

## Roadmap

These are proposed improvements, not existing features:

- Expand automated tests for analysis and macOS installation.
- Add more reproducible demo reports and original story templates.
- Improve clip continuity, review tools and manifest authoring.
- Evaluate additional supported provider integrations and cost estimates.

## Contributing

Contributions, reproducible bug reports and documentation improvements are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and the [issue tracker](https://github.com/jeevankag2006-tech/rea-videos-free/issues). For sensitive security reports, follow [SECURITY.md](SECURITY.md). Never upload secrets, browser sessions, private input videos or media you do not have permission to redistribute.

## License and attribution

REA Videos Free is an independently maintained community edition, licensed under [Apache 2.0](LICENSE). **Jeevan V** maintains this edition and its added Terminal/Flow workflows. Original upstream authorship, copyright and modification notices are retained in [NOTICE](NOTICE) and [LICENSE](LICENSE). This is not an official Google product or the original upstream release.

---

<div align="center">
  <strong>Analyze with evidence. Create with intent.</strong>
  <p>Maintained by Jeevan V · Open-source video tooling</p>
  <a href="https://github.com/jeevankag2006-tech/rea-videos-free">GitHub</a> · <a href="https://github.com/jeevankag2006-tech/rea-videos-free/issues">Report an issue</a> · <a href="https://github.com/jeevankag2006-tech/rea-videos-free/stargazers">Star the project if it helps you</a>
</div>
