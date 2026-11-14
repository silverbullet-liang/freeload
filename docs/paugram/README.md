# Paugram NetEase

Song detail, full timestamped lyrics and a 250x250 cover as JSON. No audio URL — pair it with a player source.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Paugram NetEase](https://api.paugram.com/netease/) |
| Endpoint | `https://api.paugram.com/netease/?id=<id>` |
| Auth | None |
| Free tier | Free, no documented quota |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
curl 'https://api.paugram.com/netease/?id=186016'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `id` | yes | Netease track id. |

## Limits

- No published rate limit.

## Gotchas

- No audio stream: combine with Meting or the official outer URL if you need playback.
- Cover is capped at 250x250 — do not stretch it to a full-screen background.

## Links

- [Endpoint](https://api.paugram.com/netease/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
