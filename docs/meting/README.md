# Injahow Meting

A minimal Meting endpoint: `type=url` streams the MP3 itself, `type=song` returns metadata, `type=lrc` returns the lyric file.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Injahow Meting](https://api.injahow.cn/meting/) |
| Endpoint | `https://api.injahow.cn/meting/?type=<url&#124;song&#124;lrc>&id=<id>` |
| Auth | None |
| Free tier | Free, no documented quota |
| Signup gate | None |
| Rating | Top pick |

## Quick start

```bash
curl -o song.mp3 'https://api.injahow.cn/meting/?type=url&id=186016'
curl 'https://api.injahow.cn/meting/?type=song&id=186016'
```

```javascript
// <audio> 直接吃 url 模式，不用自己解 JSON
const audio = new Audio('https://api.injahow.cn/meting/?type=url&id=186016');
audio.play();
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `type` | yes | `url` (audio stream), `song` (metadata), `lrc` (lyrics). |
| `id` | yes | Track id. |
| `server` | no | Source platform, defaults to netease. |

## Limits

- Direct links expire — resolve per play.
- Single point of failure with no fallback host.

## Gotchas

- Cover art needs the cover id from the `type=song` response, not the track id.
- Handy for `<audio src>` because the URL itself is the stream.

## Links

- [Endpoint](https://api.injahow.cn/meting/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
