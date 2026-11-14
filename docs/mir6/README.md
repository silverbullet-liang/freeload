# Mir6 API (18 endpoints)

A personal-run free API collection: IP geolocation, phone attribution, Bilibili parsing, DNS, QR codes, quotes and more. No signup, about 360k calls/day site-wide.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [米人 API（18 个免费接口）](https://api.mir6.com/api/bzjiexi) |
| Endpoint | `https://api.mir6.com/api/<name>` |
| Auth | None |
| Free tier | Free, shared rate limits |
| Signup gate | None |
| Rating | Excellent |

## Quick start

```bash
# 四类常见用法
curl 'https://api.mir6.com/api/ip_json?ip=8.8.8.8'
curl 'https://api.mir6.com/api/yulu'
curl 'https://api.mir6.com/api/bzjiexi?url=<bilibili-url>'
curl 'https://api.mir6.com/api/lanzou?url=<lanzou-url>&down=false'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `ip` | no | For `/api/ip_json?ip=` — returns district-level geolocation. |
| `url` | no | For `/api/bzjiexi` and `/api/lanzou` — the target share link. |

## Limits

- Shared pool — expect throttling at peak hours.
- Bilibili parsing covers ordinary videos only, not bangumi/movies/TV.

## Gotchas

- Response shapes are inconsistent: some return `{code, msg, data}`, others return a bare `text` field. Check each doc page.
- The Lanzou parser returned `{"code":201,"msg":"所有链接变体均尝试失败"}` for the documented sample link — success depends on Lanzou's current domain.
- Single-person operation: do not make it your only path.

## Links

- [Docs](https://api.mir6.com/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
