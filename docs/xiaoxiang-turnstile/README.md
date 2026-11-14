# Xiaoxiang shared Turnstile

A shared Cloudflare Turnstile instance: embed the widget with someone else's sitekey, submit the token, get a verdict. No Cloudflare account needed.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [小象人机认证](https://xiaoxianghost.42web.io/renji/) |
| Endpoint | `https://xiaoxianghost.42web.io/renji/ (form POST → HTML response)` |
| Auth | None — sitekey `0x4AAAAAADfVUwxVYi1RFGI0` is public and shared |
| Free tier | Free, no signup |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
# 校验只回 HTML，没有 JSON API；服务端直连还会被 InfinityFree 的 /aes.js 挑战挡住
# 只能在浏览器里用：页面嵌 data-sitekey，提交表单到它那里
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `cf-turnstile-response` | yes | Token produced by the widget. |

## Limits

- Shared sitekey: if others abuse it, everyone gets rate-limited together.
- HTML-only response, no JSON.

## Gotchas

- The host runs on InfinityFree, so it carries the `/aes.js` challenge — server-side calls cannot fetch the real page. Browser-side only.
- Registered Turnstile is free up to 1M verifications/month and takes minutes to set up; do that for anything real.
- Third-party maintained: it can be shut down at any time.

## Links

- [Instance](https://xiaoxianghost.42web.io/renji/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
