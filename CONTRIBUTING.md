# Contributing to U.T.A.H. Runtime

Thank you for your interest in [utah_runtime](https://github.com/utahisnotastate/utah_runtime).

## Development setup

```bash
git clone https://github.com/utahisnotastate/utah_runtime.git
cd utah_runtime
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Requires **Python 3.10+** and **Node.js 18+**.

## Before you open a PR

1. Run the full test suite (command above).
2. Keep changes focused; match existing style in `core/`.
3. Do not commit secrets, `.env`, or `~/.utah_cache` contents.
4. Update English docs when behavior changes; add translated docs only in the matching `docs/<locale>/` tree (one language per file).

## Reporting issues

Include OS, `python --version`, `node --version`, the exact command you ran, and relevant log lines (`[U.T.A.H.]`, `[LAZARUS]`, `[CHRONO]`).

## Security

See [SECURITY.md](SECURITY.md) for reporting vulnerabilities.
