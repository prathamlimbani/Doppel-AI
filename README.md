# DoppelAI

Personality-Based Interactive Storytelling System — repository skeleton for development.

This repo contains:
- `src/` : Python source modules (data processing, model integration, demo)
- `data/` : sample dataset and personality questions
- `notebooks/` : starter notebook for exploration
- `models/` : (empty) place to store trained weights or checkpoints
- `paper/` : research paper (reference) — included if provided by the author

## Quick start

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. Prepare data: place your dataset files into `data/`. A sample `data/sample_responses.csv` is included.

3. Run preprocessing:
```bash
python src/preprocessing.py --input data/sample_responses.csv --output data/processed.pkl
```

4. Run demo story generation (uses GPT-2 stub in `src/model.py`):
```bash
python src/demo.py
```

## How to publish to GitHub

```bash
git init
git add .
git commit -m "Initial commit: DoppelAI repo skeleton"
# create repo on GitHub and set origin, or use GitHub CLI:
gh repo create prathamlimbani/DoppelAI --public --source=. --remote=origin
git push -u origin main
```