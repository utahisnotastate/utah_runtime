# Retsept: CI Transmute värav

```yaml
- run: |
    python -c "
    from main import transmute_code
    import pathlib
    code = pathlib.Path('ai-output/generated.js').read_text()
    r = transmute_code(code)
    assert r['status'] in ('ok','healed'), r.get('error')
    "
```

Poliitika: luba või keela `healed` (`iterations > 0`).

[AI parandus](heal-ai-generated-code.md)
