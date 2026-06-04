# 食谱：CI 中的 Transmute 门禁

```yaml
- run: |
    python -c "
    from main import transmute_code
    import pathlib
    code = pathlib.Path('ai-output/generated.js').read_text()
    r = transmute_code(code)
    assert r['status'] in ('ok','healed'), r.get('error')
    pathlib.Path('ai-output/generated.healed.js').write_text(r['healed_code'])
    "
```

**预期结果：** 流水线在无法修复时失败；成功时写出 `generated.healed.js` 构件。

[AI 修复食谱](heal-ai-generated-code.md)
