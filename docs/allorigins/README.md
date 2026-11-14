# AllOrigins

Long-standing CORS proxy with two modes: `/raw` returns the body untouched, `/get` wraps status code, content type and body in JSON. No key, no signup.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [AllOrigins](https://api.allorigins.win/raw?url=https://example.com) |
| Endpoint | `GET https://api.allorigins.win/raw?url=<target>  ·  GET https://api.allorigins.win/get?url=<target>` |
| Auth | None |
| Free tier | Free, no documented quota |
| Signup gate | None |
| Rating | Meh |

## Quick start

```bash
curl -s 'https://api.allorigins.win/raw?url=https%3A%2F%2Fexample.com'

# JSON envelope: { contents, status: { http_code, content_type, ... } }
curl -s 'https://api.allorigins.win/get?url=https%3A%2F%2Fexample.com'
```

```javascript
const r = await fetch('https://api.allorigins.win/get?url=' + encodeURIComponent('https://example.com'));
const j = await r.json();
console.log(j.status.http_code, j.contents.slice(0, 80));
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `url` | yes | Target URL, URL-encoded. |
| `charset` | no | Force output encoding on `/raw` (e.g. `utf-8`). |

## Limits

- No published rate limit or SLA.
- No streaming, no WebSocket.

## Gotchas

- Measured on 2026-11-14: repeated 520/522 from Cloudflare (origin unreachable). Treat availability as opportunistic.
- `/get` nests the body as a string, so JSON targets must be parsed twice.
- Because it buffers the whole response, large payloads time out.

## Links

- [Homepage](https://allorigins.win/)
- [Raw mode](https://api.allorigins.win/raw?url=https://example.com)

---

[← Back to the list](../../README.en.md) · Last checked 2026-11-14
