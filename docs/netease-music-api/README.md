# NeteaseCloudMusicApi public instance

A public NeteaseCloudMusicApi instance: search, direct links, song detail and lyrics, same routes as the well-known self-hostable project.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [zm.wwoyun.cn](https://zm.wwoyun.cn) |
| Endpoint | `https://zm.wwoyun.cn/<route>` |
| Auth | None (public instance, no login cookie) |
| Free tier | Free, no documented quota |
| Signup gate | None |
| Rating | Top pick |

## Quick start

```bash
curl 'https://zm.wwoyun.cn/search?keywords=周杰伦'
curl 'https://zm.wwoyun.cn/song/url?id=186016'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `keywords` | yes | For `/search` — the song or artist. |
| `id` | yes | For `/song/url` and `/lyric` — the track id from a search result. |

## Limits

- No SLA — it is someone else's server.
- Direct links expire within hours.

## Gotchas

- Never hardcode a resolved URL; always resolve at play time.
- Some tracks only return a 30-second preview — `br` is not a quality promise.
- Self-host NeteaseCloudMusicApi if you need stability; this instance is for demos.

## Links

- [Instance](https://zm.wwoyun.cn)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
