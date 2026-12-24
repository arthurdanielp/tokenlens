"""Local prompt sizing and decimal cost projections."""

import argparse
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

import tiktoken
from requests import RequestException


def analyze(
    data: str | list[dict[str, str]],
    prices: dict | None = None,
    output_tokens: int = 0,
    encoding: str = "cl100k_base",
) -> list[dict]:
    """Compute one comparison row per model, preserving configured order."""
    if type(output_tokens) != int or output_tokens < 0:
        raise ValueError("Expected nonnegative output size")
    chat = isinstance(data, list)
    if chat:
        if not data or any(
            not isinstance(m, dict)
            or set(m) != {"role", "content"}
            or not all(isinstance(v, str) for v in m.values())
            for m in data
        ):
            raise ValueError("Expected role/content messages")
    elif not isinstance(data, str):
        raise ValueError("Expected text or messages")
    if prices is not None and (not isinstance(prices, dict) or not prices):
        raise ValueError("Expected model price object")
    rows = []
    for name, cfg in (prices or {"unpriced": {"encoding": encoding}}).items():
        if (
            not name
            or not isinstance(cfg, dict)
            or not isinstance(cfg.get("encoding"), str)
        ):
            raise ValueError("Missing model or encoding")
        enc = tiktoken.get_encoding(cfg["encoding"])
        n = (
            sum(len(enc.encode_ordinary(v)) for m in data for v in m.values())
            if chat
            else len(enc.encode_ordinary(data))
        )
        total = n + (3 * len(data) + 3 if chat else 0)
        row = {
            "model": name,
            "encoding": enc.name,
            "exact_text_tokens": n,
            "input_tokens": total,
            "input_estimated": chat,
            "output_estimate": output_tokens,
        }
        if prices:
            try:
                rates = [Decimal(str(cfg.get(k))) for k in ("input", "output")]
            except InvalidOperation:
                raise ValueError("Invalid rate") from None
            if any(not r.is_finite() or r < 0 for r in rates):
                raise ValueError("Invalid rate")
            a, b = rates[0] * total / 1000000, rates[1] * output_tokens / 1000000
            row.update(input_cost=str(a), output_cost=str(b), total_cost=str(a + b))
        rows.append(row)
    return rows


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--text")
    g.add_argument("--file", type=Path)
    g.add_argument("--chat", type=Path)
    p.add_argument("--prices", type=Path)
    p.add_argument("--encoding", default="cl100k_base")
    p.add_argument("--output-tokens", type=int, default=0)
    a = p.parse_args()
    try:
        data = (
            a.text
            if a.text is not None
            else (a.chat or a.file).read_bytes().decode("utf8")
        )
        if a.chat:
            data = json.loads(data)
            if not isinstance(data, list):
                raise ValueError("Expected message array")
        prices = (
            json.loads(a.prices.read_text("utf8"), parse_float=Decimal)
            if a.prices
            else None
        )
        if a.prices and prices is None:
            raise ValueError("Missing prices")
        print(json.dumps(analyze(data, prices, a.output_tokens, a.encoding), indent=2))
    except (ValueError, OSError, RequestException, ArithmeticError) as e:
        p.error(str(e))
