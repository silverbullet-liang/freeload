# CORSmirror

One-line CORS mirror: put the target after `?url=`, get the body back with permissive CORS headers attached. Runs on Cloudflare Pages, so cached hits are nearly free.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [CORSmirror](https://corsmirror.com/v1?url=https://example.com) |
| Endpoint | `GET https://corsmirror.com/v1?url=<target-url>` |
| Auth | None |
| Free tier | Free, no documented quota |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
curl -s 'https://corsmirror.com/v1?url=https://example.com' | head -5
```

```javascript
const r = await fetch('https://corsmirror.com/v1?url=https://example.com');
console.log(r.headers.get('access-control-allow-origin')); // *
console.log(await r.text());
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `url` | yes | Target URL. Must be publicly reachable. |

## Limits

- GET and HEAD only (`Allow: GET, HEAD`); POST/PUT/DELETE return 405.
- No published rate limit — treat it as best-effort.
- Cloudflare edge cache can serve stale copies; check `cf-cache-status` and `age`.

## Gotchas

- Any upstream auth must be expressible as a plain header; cookies do not travel.
- Because responses are cached, date-sensitive endpoints can look frozen.
- Self-hostable: the repo builds a Cloudflare Pages worker, so you can run your own copy with no third-party dependency.

## Links

- [Homepage](https://corsmirror.com/)
- [Source](https://github.com/corsmirror/corsmirror-cf)

---

[← Back to the list](../../README.en.md) · Last checked 2026-11-14
