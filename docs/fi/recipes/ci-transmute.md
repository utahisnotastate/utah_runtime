# Resepti: CI Transmute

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

[AI korjaus](heal-ai-generated-code.md)
