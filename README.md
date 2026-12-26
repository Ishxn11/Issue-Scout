# GitHub Issue Helper

Loads open issues from the [dlt](https://github.com/dlt-hub/dlt) repository into DuckDB, then lets you list beginner-friendly ones, search them, and ask questions about them with a local AI model.

## Setup

Requires Python, Git and [Ollama](https://ollama.com). Commands are for Windows.

```
git clone https://github.com/YOUR-USERNAME/github-issue-helper.git
cd github-issue-helper
python -m venv .venv
.venv\Scripts\activate
pip install "dlt[duckdb]" requests haystack-ai ollama-haystack
ollama pull llama3.2
```

On Mac or Linux, activate with `source .venv/bin/activate`.

## Usage

Run the loader first, as the other scripts read its database.

```
python load_issues.py   # fetch open issues and save them
python view.py          # list "good first issue" tasks
python search.py        # keyword search over issues
python ask.py           # ask a question about issues
```

## How it works

1. **Load:** dlt fetches issues from the GitHub API into DuckDB, using `merge` to avoid duplicates.
2. **Retrieve:** Haystack finds matching issues using BM25 keyword search.
3. **Generate:** Llama 3.2, running locally with Ollama, answers from the retrieved text.

## Evaluation

Question: *What is missing for read_csv in the filesystem tutorial?*

| Setting | Right issue found | Answer |
|---|---|---|
| top_k=3 | Yes | Partly correct, mixed up issues |
| top_k=1 and stricter prompt | Yes | Correct |

## Limitations

- BM25 matches words, not meaning.
- Small local models can give wrong answers, so check the source links.
- Using `top_k=1` works poorly for questions that need several issues.
- Issues closed after loading stay in the local database.

## Built with

Python, dlt, DuckDB, Haystack, Ollama