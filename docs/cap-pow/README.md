# Cap PoW (main instance)

Open-source proof-of-work CAPTCHA. The official widget runs on Cloudflare Workers: embed it, solve a PoW, verify the token server-side. No key, no account.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Cap PoW 人机验证](https://captcha.gurl.eu.org) |
| Endpoint | `Widget: https://captcha.gurl.eu.org  ·  Verify: POST /siteverify` |
| Auth | None |
| Free tier | Free and self-hostable |
| Signup gate | None |
| Rating | Excellent |

## Quick start

```javascript
// 前端：引入官方 cap-widget，算完拿 token 交给你的后端
// 后端：POST /siteverify { token, channel } 校验，失败一律拒绝
const r = await fetch('/siteverify', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ token, channel }),
});
if (!(await r.json()).success) throw new Error('captcha failed');
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `token` | yes | PoW solution returned by the widget. |
| `channel` | yes | Which instance issued it — tokens are per-instance. |

## Limits

- Tokens are single-use and bound to the issuing instance.
- Cloudflare Workers instance returns 403 on some networks — keep a fallback.

## Gotchas

- PoW proves work, not humanity: scripts can still solve it. It stops cheap spam, not determined bots.
- Fail-closed: if verification errors, reject the request rather than letting it through.
- Self-hosting means issuing challenges yourself — it is not just dropping in a script tag.
- Widget docs live at trycap.dev (the old capjs.js.org now redirects).

## Links

- [Docs](https://trycap.dev)
- [Instance](https://captcha.gurl.eu.org)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
