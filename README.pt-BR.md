# TokenLens

![Python](https://img.shields.io/badge/Python-3.11%2B-325e89) ![pytest](https://img.shields.io/badge/tests-pytest-195073) ![Ruff](https://img.shields.io/badge/lint-Ruff-463694)

[English](README.md) · [Português](README.pt-BR.md) · 0.1.0

Conte tokens com tiktoken e compare o custo de um prompt entre modelos com preços definidos por você.

## Instalação local e exemplo

Com Python 3.11 ou superior, em um ambiente virtual ativo, execute na raiz do projeto.

```powershell
python -m pip install ".[dev]"
tokenlens --file examples/input.txt --prices examples/prices.json --output-tokens 100
```

## Referência e configuração

Escolha `--text "Olá"`, `--file caminho` (UTF-8) ou `--chat examples/chat.json`. A saída é JSON. Sem preços, use `--encoding cl100k_base`. Importe `analyze` de `arthurdanielp_tokenlens` e chame `analyze("Olá", output_tokens=20)` ou passe uma lista de objetos com role e content.

Edite [prices.json](examples/prices.json) com a codificação tiktoken correspondente e as tarifas por milhão de tokens de entrada e saída na mesma moeda. Os valores são fictícios. As parcelas e o total são strings decimais.

## Testes

```powershell
python -m pytest
ruff check .
ruff format --check .
```

## Limitações

A contagem é exata para texto comum na codificação escolhida. Para chat, a estimativa soma três tokens por mensagem e três por conversa aos campos codificados separadamente. Formatação e cobrança variam por provedor. A saída é uma previsão. O primeiro uso pode baixar vocabulários. Nenhum prompt é enviado a modelos.

## Roadmap

Incluir tarifas específicas para entrada em cache.

## Contribuição e licença

[CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [MIT](LICENSE)
