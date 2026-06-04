# 从 Node.js、Deno 和 NPM 迁移

**渐进式**迁移，避免高风险「一刀切」。

| NPM / Node 习惯 | U.T.A.H. 对应 |
|-----------------|---------------|
| `npm install` | 常不需要；URL → `~/.utah_cache` |
| `npm install stripe` | `Utah.Stripe.charge` + `UTAH_API_KEY` |
| 崩溃重启 | Lazarus + Chrono |
| `node app.js` | 语法相同，换一层编排 |

## 阶段

1. **第 1 周** — URL 导入 + `py main.py`  
2. **第 2–3 周** — 用语义 API 替换 SDK  
3. **第 4 周** — `--context` 保护结账  
4. **持续** — CI transmute  

暂不建议迁移：大型 React/Next、native 插件、亚毫秒延迟系统。

回滚：仍可 `node app.js`；验证通过前保留 `package.json`。

## 生产试点清单

- [ ] 测试通过  
- [ ] 密钥在环境变量中  
- [ ] Chrono context 与真实 session/购物车存储一致  
- [ ] 明确 Lazarus 是否允许写生产源文件  
- [ ] 监控 `/health` 与修复失败率  

[教程目录](tutorials/README.md)
