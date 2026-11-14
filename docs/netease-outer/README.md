# Netease official outer URL

A plain URL that 302s to a CDN stream with `Access-Control-Allow-Origin: *` — the shortest path from a song id to a playable `<audio>`.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [网易云官方外链](https://music.163.com/song/media/outer/url?id={id}.mp3) |
| Endpoint | `GET https://music.163.com/song/media/outer/url?id=<id>.mp3` |
| Auth | None |
| Free tier | Free, no quota (standard/preview quality only) |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
curl -L -o song.mp3 'https://music.163.com/song/media/outer/url?id=186016.mp3'
```

```javascript
document.querySelector('audio').src =
  'https://music.163.com/song/media/outer/url?id=186016.mp3';
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `id` | yes | Track id; the `.mp3` suffix is part of the path. |

## Limits

- Links expire in tens of minutes.
- Standard/preview quality only.

## Gotchas

- Copyright-restricted tracks return 404 or redirect to nothing — handle that case explicitly.
- No key, no signup: this is the simplest of the music options, and the least capable.

## Links

- [Example](https://music.163.com/song/media/outer/url?id=186016.mp3)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
