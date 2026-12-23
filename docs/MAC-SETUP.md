# macOS / Apple Silicon Terminal setup

Maintainer: **Jeevan V**. Tested generation in this workflow was reported by the maintainer on a Mac M2 using an existing Google AI Pro/Flow subscription. This release's orchestration is new; live cloud calls were not run during packaging.

## Install

Install Homebrew from <https://brew.sh> if necessary. In the extracted repository:

```bash
bash scripts/setup_mac.sh
source .venv/bin/activate
rea-videos-free --help
```

For OCR and local speech recognition (extra downloads; Hindi is not guaranteed by upstream ASR):

```bash
python -m pip install -e '.[ocr,asr]'
python -m pip uninstall -y opencv-python
python -m pip install --force-reinstall --no-deps 'opencv-python-headless>=4.8,<5'
```

## Local analysis

```bash
VIDEO="$(osascript -e 'POSIX path of (choose file with prompt "Choose your video")')"
rea-videos-free decompose "$VIDEO" -o "$HOME/Desktop/AdvancedAnalysis" --no-vlm --lang en
open "$HOME/Desktop/AdvancedAnalysis/report.html"
rea-videos-free pdf "$HOME/Desktop/AdvancedAnalysis"
```

PDF needs a supported local browser. First model downloads can require internet. Offline heuristics cannot prove the production method. An agent can review extracted frames with upstream `review` / `apply-review`; see `docs/cli.md`.

## Optional official Gemini analysis API

Get an API key at <https://aistudio.google.com/apikey>. In Zsh, enter it without echoing:

```bash
read -rs 'GEMINI_API_KEY?Gemini API key: '
export GEMINI_API_KEY
echo
rea-videos-free decompose "$VIDEO" -o "$HOME/Desktop/AdvancedAnalysisGemini" --vlm --lang en
```

No API key is needed for local analysis. A Gemini consumer subscription and a developer API project are separate. HTTP 429 means a rate/quota restriction; 503 indicates temporary service unavailability. Check official usage and pricing; do not keep resubmitting a failed paid request. Do not commit your key. Official API video generation is optional and separately billed/limited; see <https://ai.google.dev/gemini-api/docs/video> for the current supported API and model IDs. This fork does not bundle the experimental blocking SDK test from earlier development.

## Optional Flow subscription workflow (no Gemini API key)

`gflow-cli` is **unofficial third-party software**, maintained independently by [ffroliva](https://github.com/ffroliva/gflow-cli). Review its source and Google's terms before using it. It uses your authenticated Flow account; browser session data is sensitive. Account availability, supported models and credit pricing may change. This repository does not collect browser cookies or credentials, and never attempts to evade rate limits or account restrictions. You can use the official Flow website instead.

```bash
bash scripts/setup_mac.sh --flow
source .venv/bin/activate
export PATH="$HOME/.local/bin:$PATH"
gflow auth login --browser chrome
gflow auth status
gflow credits user
gflow models list
```

If the login command changes, check `gflow auth login --help`. Only sign in to your own account. Verify publisher and installed version independently. No Cloud billing is required for using already-available eligible Flow credits; this does not mean unlimited free generation.

First, test the same four-second food prompt used on the Mac M2:

```bash
rea-flow plan examples/smoke-test.json
rea-flow generate examples/smoke-test.json --out out/test --execute --budget 5
open out/test/scene_01.mp4
```

The cap may be too low if the provider changes pricing; review its quote before changing it. The earlier manually verified command used the same 5-credit cap.

## Full story, dry run first

```bash
rea-flow plan examples/saas-bahu.json
rea-flow generate examples/saas-bahu.json --out out/family --first 1 --execute --budget 10
open out/family/scene_01.mp4
rea-flow generate examples/saas-bahu.json --out out/family --execute --budget 60
rea-flow assemble examples/saas-bahu.json --out out/family --output-file ~/Desktop/Saas_Bahu_Final.mp4
```

For the 146-second Aloo Patties story replace `saas-bahu.json` with `aloo-patties.json`, use a different output directory, and set the batch cap to 146 at 360p if the live quotes permit. Caps are authorization ceilings, not guaranteed credit prices. A dry run never contacts Flow. Existing valid clips are skipped. A pending marker requires manual inspection of Flow and output files before retrying. Multiple processes should not use the same output directory. Generated content may need human review for character, voice and continuity; duration normalization can freeze a final frame or trim the model output.

For the original optional Capsule Cinema backend, see [upstream integration notes](capsule-cinema.md). The new `rea-flow` runner is independent of that backend.
