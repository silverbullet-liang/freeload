# CORS proxy (self-hosted path style)

A path-style CORS proxy: append the full target URL after `/cors/`. All seven common methods work, request bodies and headers pass through untouched, and a `/rate-status` endpoint reports the remaining quota.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [豆包跨域代理（自建）](https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/) |
| Endpoint | `ANY https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/cors/<target-url>` |
| Auth | None |
| Free tier | 500,000 requests + 5 GB per IP per day, reset at UTC 00:00 |
| Signup gate | None |
| Rating | Top pick |

## Quick start

```bash
curl 'https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/cors/https://api.github.com/repos/silverbullet-liang/freeload'
```

```javascript
const base = 'https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/cors/';
const res = await fetch(base + 'https://jsonplaceholder.typicode.com/posts/1');
console.log(await res.json());

// POST: body and Content-Type pass through
await fetch(base + 'https://postman-echo.com/post', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ a: 1 }),
});
```

## Response

```json
{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
}
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `<target-url>` | yes | Full URL including `http://` or `https://`. Query strings pass through as-is; encode `#` before sending. |

## Limits

- 500,000 requests and 5 GB egress per IP per day, counted separately; either dimension exhausted returns 429 with a `reason` field (`requests` or `bytes`).
- Upstream timeout 15 s. Request body cap 10 MB (413 beyond).
- Private and loopback targets are rejected with `target_forbidden`.
- Quota is per IP, so a shared NAT burns it collectively.

## Gotchas

- No WebSocket, no SSE: streaming endpoints (typewriter UIs) do not work.
- Upstream redirects are rewritten to proxy paths; the original target is in `X-Upstream-Location`.
- `set-cookie` is stripped, so cookie-authenticated endpoints cannot be proxied.
- `content-encoding`, `content-length`, CSP, `X-Frame-Options` and HSTS are also stripped or recomputed.
- Error bodies are JSON: `invalid_target_url`, `target_forbidden`, `payload_too_large`, `rate_limited`, `upstream_error`, `upstream_timeout`.

## Links

- [Proxy UI & docs](https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/)
- [Quota status endpoint](https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/rate-status)

---

[← Back to the list](../../README.en.md) · Last checked 2026-11-14
