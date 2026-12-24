import json

import pytest

from arthurdanielp_tokenlens import analyze, main


def test_ordinary():
    assert analyze("Hello world")[0]["exact_text_tokens"] == 2
    assert analyze("<|endoftext|>")[0]["input_tokens"] > 1


def test_chat():
    row = analyze([{"role": "user", "content": "Hello"}])[0]
    assert (
        row["input_estimated"]
        and row["input_tokens"] == 8
        and row["exact_text_tokens"] == 2
    )


def test_compare():
    cfg = {"encoding": "cl100k_base", "input": 1, "output": 2}
    a, b = analyze("Hello", {"a": cfg, "b": dict(cfg, input=3)}, 5)
    assert (a["total_cost"], b["total_cost"]) == ("0.000011", "0.000013")


@pytest.mark.parametrize("bad", [-1, None, "NaN", "Infinity"])
def test_rate(bad):
    with pytest.raises(ValueError):
        analyze("hi", {"a": {"encoding": "cl100k_base", "input": bad, "output": 1}})


def test_message_shape():
    with pytest.raises(ValueError):
        analyze([{"role": "user"}])


def test_file(monkeypatch, tmp_path, capsys):
    f = tmp_path / "x"
    f.write_bytes(b"hello\r\n")
    monkeypatch.setattr("sys.argv", ["tokenlens", "--file", str(f)])
    main()
    assert json.loads(capsys.readouterr().out) == analyze("hello\r\n")


def test_two_vocabularies():
    rows = analyze(
        "antidisestablishmentarianism",
        {
            name: {"encoding": name, "input": 1, "output": 1}
            for name in ("cl100k_base", "r50k_base")
        },
    )
    assert [row["exact_text_tokens"] for row in rows] == [6, 5]
