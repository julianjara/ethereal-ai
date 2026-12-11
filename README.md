# Ethereal AI

My first AI app, built while following Anthropic's
[Building with the Claude API](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api)
course. Instead of a paid API key, I run a local model with [Ollama](https://ollama.com),
using the same `anthropic` Python SDK as the course.

## Prerequisites

- Python 3.10+ (Ubuntu / WSL)
- [Ollama](https://ollama.com) (recent version, with Anthropic API compatibility)

## Setup

```bash
# 1. Install Ollama and pull a model
curl -fsSL https://ollama.com/install.sh | sh
ollama pull qwen3:4b

# 2. Clone and enter the project
git clone https://github.com/julianjara/ethereal-ai.git
cd ethereal-ai

# 3. Create a virtual environment and install dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
```

## Run

```bash
python hello.py
```

Expected output: a short greeting from the model.

## Every time you want to play with the model again

The Ollama service is not enabled at boot, so after a restart (or whenever
it has been stopped) run these steps:

```bash
# Start Ollama
sudo systemctl start ollama

# Go to your project
cd ~/playground/Ethereal/ethereal-ai

# Verify the API is responding
curl http://localhost:11434/api/version

# Activate Python environment
source .venv/bin/activate

# Run the app
python hello.py
```

## Files

- `setup_client.py` loads `.env` and creates the shared `client` and `model`
- `hello.py` is the first request

## Notes

Local models differ from Claude in quality and in feature support
(tool use, caching, thinking). This repo is for learning the API shape.
