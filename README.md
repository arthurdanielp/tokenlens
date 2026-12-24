# TokenLens

![Python](https://img.shields.io/badge/Python-3.11%2B-325e89) ![pytest](https://img.shields.io/badge/tests-pytest-195073) ![Ruff](https://img.shields.io/badge/lint-Ruff-463694)

[English](README.md) · [Português](README.pt-BR.md) · 0.1.0

Count text tokens with tiktoken and compare prompt budgets across user-defined model prices.

## Local setup and example

With Python 3.11 or newer, run from the project root in an active virtual environment.

```powershell
python -m pip install ".[dev]"
tokenlens --file examples/input.txt --prices examples/prices.json --output-tokens 100
```

## Reference and configuration

Use `--text "Hello"`, `--file path` (UTF-8) or `--chat examples/chat.json`. JSON goes to stdout. Without prices use `--encoding cl100k_base`. Import `analyze` from `arthurdanielp_tokenlens` and call `analyze("Hello", output_tokens=20)` or pass a list of role/content dictionaries.

Edit [prices.json](examples/prices.json) with the matching tiktoken encoding and input/output rates per million tokens in one currency. The example uses fictional rates. Each row reports both charges and their sum as decimal strings.

## Tests

```powershell
python -m pytest
ruff check .
ruff format --check .
```

## Limitations

Text counts are exact for ordinary text in the chosen encoding. Chat adds three tokens per message and three per conversation to the separately encoded fields as an estimate. Provider framing and billing vary. Output size is a forecast. First use may download vocabulary files. No prompts go to a model.

## Roadmap

Add separate rates for cached input.

## Contributing and license

[CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [MIT](LICENSE)
