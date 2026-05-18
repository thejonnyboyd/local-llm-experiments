# Local LLM experiments

Hands-on experiments running open-weight language models locally on a Macbook Pro M5, using Microsoft's [Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/) SDK. Each notebook is a self-contained experiment that builds on the last.

The goal is to develop grounded intuition about what local models can and can't do, what scale actually buys you, and where the tradeoffs sit.

Companion writing is being developed for Medium (linked per experiment below when published).

## Why this repo exists

Most "local LLM" tutorials stop at "look, it runs on my laptop". This repo goes a step further and actually measures things: speed, accuracy, failure modes, and the gap between what models claim to do and what they actually do.

Findings so far include:

- The smallest model in the catalogue refused a request the larger models attempted, citing "programming guidelines" — on a task with no safety implications.
- Model size fixes some failures (length-following, factual recall) but not others (character-level operations like spelling words backwards).
- Tokens-per-second is a misleading benchmark — a "slower" model that produces shorter, more on-target answers can be faster end-to-end.

## Setup

### Requirements

- macOS (tested on Apple Silicon)
- Python 3.12 — earlier versions don't work because of type-annotation syntax used in `foundry-local-sdk`
- Homebrew, for installing Python if needed

### First-time setup

```bash
# 1. Install Python 3.12 if you don't have it
brew install python@3.12

# 2. Clone and create a virtual environment
git clone https://github.com/thejonnyboyd/local-llm-experiments.git
cd local-llm-experiments
/opt/homebrew/bin/python3.12 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Register a Jupyter kernel for VS Code / Jupyter
python -m ipykernel install --user --name=local-llm --display-name "Local LLM (3.12)"

# 5. Verify everything works
python setup/verify_catalogue.py
```

If `verify_catalogue.py` prints a non-zero model count, you're ready.

### Running the experiments

Open any notebook in `experiments/` in VS Code (or Jupyter). Select the "Local LLM (3.12)" kernel from the top-right kernel picker. Run cells top to bottom.

The first time you use a model it will download (a few hundred MB to ~2GB depending on the model). Subsequent runs use the cache.

## Repo structure

```
local-llm-experiments/
├── setup/                  # one-off setup and exploration scripts
│   ├── list_models.py    # sanity check: SDK works, catalogue loads and shows models
├── experiments/            # notebooks, one per experiment
│   ├── 01-first-chat.ipynb
│   └── 02-comparing_local_models.ipynb
├── requirements.txt
└── README.md
```

`lib/` and `projects/` may appear later as reusable code emerges from the notebooks.

## Experiments

| # | Notebook | What it tests | Status | Writeup |
|---|----------|---------------|--------|---------|
| 01 | `01-first-chat.ipynb` | First chat with a local model — load, single-shot, multi-turn, streaming | ✅ Complete | _coming soon_ |
| 02 | `02-model-comparison.ipynb` | Same prompts across three models with latency measurement | ✅ Complete | _coming soon_ |
| 03 | _planned_ | Prompt engineering playground — temperature, system prompts, few-shot | 🔜 Next | — |
| 04 | _planned_ | Structured output extraction (article → JSON) | 🔜 | — |
| 05 | _planned_ | RAG from scratch on local notes — no frameworks | 🔜 | — |
| 06 | _planned_ | Tool use / agent loop with a small model | 🔜 | — |
| 07 | _planned_ | Local vs frontier — same task, Foundry Local vs Claude API | 🔜 | — |

## Models used so far

| Alias | Params | Notes |
|---|---|---|
| `qwen2.5-0.5b` | 0.5B | Fastest, most verbose, weakest instruction-following |
| `qwen2.5-1.5b` | 1.5B | Best balance of size, speed, and brevity |
| `phi-3.5-mini` | 3.8B | Best factual recall; slowest |

## Known limitations

- **No `max_tokens` or temperature control** through the SDK's `complete_chat` method. Notebook 03 onwards will use the raw OpenAI client against Foundry Local's HTTP server to get the full parameter surface.
- **Run-to-run variation is real**. Without a fixed temperature/seed, the same prompt produces different outputs on different runs. Treat individual examples as illustrative, not definitive.
- **macOS-only paths** in the setup instructions. Linux and Windows will work with `foundry-local-sdk` but the venv and Homebrew steps differ.

## Contributing

This is a personal learning repo, not a library — but if you spot something wrong or have a suggestion for an experiment, open an issue. Happy to chat.