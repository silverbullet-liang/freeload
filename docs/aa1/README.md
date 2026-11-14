# Xiarou API hub

A directory of "thousands" of free endpoints with per-interface docs and uptime monitoring. Most endpoints are hosted by third-party authors, not by the platform.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [夏柔 API 聚合站](https://api.aa1.cn/) |
| Endpoint | `https://api.aa1.cn/ (directory) — each entry has its own host` |
| Auth | Mostly none; some require the author's key |
| Free tier | Free; per-endpoint limits vary by author |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
# 三个可直接跑的自家接口
curl 'https://api.aa1.cn/api/status-api/index.php'        # {"status":0}
curl -I 'https://api.aa1.cn/api/avatar-emj/?aa1=302'      # 302 → png
curl 'https://api.aa1.cn/api/status-api/list/index.php'   # HTML table, not JSON
```

## Limits

- No platform-wide quota; each author sets their own.
- Endpoint liveness varies — check the doc page's status widget before wiring it in.

## Gotchas

- It is a catalog + docs + monitoring, not a proxy: most calls go straight to third-party hosts such as `api.yeyuannb.xyz` or `api.tinyaii.top`.
- Dead endpoints linger in the catalog. The featured "free AI model" relay pointed at `openai.1rmb.tk`, a domain that no longer resolves.
- Response formats are mixed: JSON, plain text, and even HTML tables.
- Several authors ship the same feature with very different quality — compare call counts before choosing.

## Links

- [Directory](https://api.aa1.cn/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-11-04
