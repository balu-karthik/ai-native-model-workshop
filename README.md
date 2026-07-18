# AI-Native Model Workshop

A hands-on Python workshop exploring how foundation models actually work under the hood — tokenization, prompting, and hallucination — through small, runnable scripts rather than theory alone.

## What's inside

| File | What it covers |
|---|---|
| `tokenizer.py` | Explores how text is broken into tokens (the units LLMs actually "see"), and writes the results out to `tokens.csv`. |
| `tokens.csv` | Sample output from the tokenizer script — token-level breakdown of sample text. |
| `requirements.txt` | Python dependencies needed to run the workshop scripts. |

> Note: descriptions above are inferred from filenames — update these if the scripts do something more specific.

## Prerequisites

- Python 3.9+
- pip

## Setup

```bash
# Clone the repo
git clone https://github.com/balu-karthik/ai-native-model-workshop.git
cd ai-native-model-workshop

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Running the workshop

Run the scripts in order to follow the workshop flow:

```bash
# 1. See how text gets tokenized
python3 tokenizer.py

# 2. Explore prompt construction
python3 prompt.py

# 3. Observe hallucination behavior
python3 halucination.py
```

Each script is self-contained and can also be run independently.

## Workshop goals

By the end of this workshop, you should be able to:

- Explain how tokenization affects what a model can and can't "see" in a prompt
- Write and iterate on prompts more effectively, knowing how the model processes them
- Recognize common patterns that lead to hallucinated or unreliable model output

## Project structure

```
ai-native-model-workshop/
├── README.md
├── requirements.txt
├── tokenizer.py
├── tokens.csv
├── prompt.py
└── halucination.py
```

## Contributing

This is a personal workshop repo, but suggestions and corrections are welcome via issues or pull requests.
