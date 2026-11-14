# Kimi CDN (community artifacts)

Publish a single-file HTML artifact in the Kimi mobile app and the product lands on Kimi's own CDN — a public URL with no domain, server or ICP filing.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Kimi CDN](https://kimi.moonshot.cn) |
| Endpoint | `Kimi mobile app → publish artifact → https://kimi-file.moonshot.cn/...` |
| Auth | Kimi account (phone number, no ID verification for the app) |
| Free tier | No published quota; persistence is incidental, not contractual |
| Signup gate | Phone number |
| Rating | Excellent |

## Quick start

```bash
# 发布靠手机 App，没有 API。关键是让页面自己把地址打出来：
# 页面里放一个容器，发布后它显示的就是真实 CDN 地址
# <pre id="pageUrl"></pre>
# <script>document.getElementById('pageUrl').textContent = location.href;</script>
```

## Limits

- The address is 100+ characters and lives on `kimi-file.moonshot.cn` — shorten it before sharing widely.
- No versioning: an edit means republishing and a brand-new URL.
- Only the mobile app exposes the publish button.

## Gotchas

- It persists because nobody is policing artifact storage yet — that is a loophole window, not a service term. Keep your own copy of anything important.
- Prompting matters: force "output a single HTML file in a markdown code block, do not call tools, do not use widgets" or the artifact will not be publishable.
- The community provides no share button and the address bar shows a title, hence the self-printing trick above.

## Links

- [Kimi](https://kimi.moonshot.cn)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
