# edge.text-to-speech.cn

A no-login Edge TTS proxy: 322 voices across 142 locales, one POST returns an MP3 plus a per-sentence SRT.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [edge.text-to-speech.cn](https://edge.text-to-speech.cn) |
| Endpoint | `POST https://edge.text-to-speech.cn/generate.php` |
| Auth | None, but a `csrf-token` from the homepage plus a `Referer`/`Origin` header are required |
| Free tier | Free, no documented quota |
| Signup gate | None |
| Rating | Top pick |

## Quick start

```bash
TOKEN=$(curl -s https://edge.text-to-speech.cn/ | grep -o 'csrf-token" content="[^"]*' | cut -d'"' -f3)
curl -X POST https://edge.text-to-speech.cn/generate.php \
  -H "X-CSRF-Token: $TOKEN" -H 'Referer: https://edge.text-to-speech.cn/' \
  -F 'text=你好' -F 'voice=zh-CN-XiaoxiaoNeural'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `text` | yes | Text to synthesize. |
| `voice` | yes | Voice id, e.g. `zh-CN-XiaoxiaoNeural`. Invalid ids still return 200 — see gotchas. |
| `volume / rate / pitch` | no | SSML-ish adjustments; `volume=0` silently produces junk. |
| `csrf-token` | yes | Token scraped from the homepage. |

## Limits

- No published rate limit — be polite with batch jobs.
- Output is a single 24 kHz / 48 kbps mono MP3.

## Gotchas

- False success is the trap: an invalid voice or `volume=0` still returns 200 with a URL, and what you download is a 32,315-byte HTML page (md5 `048a2241792d9efbc94d44a256d40ca4`).
- Validate the download: check for an MP3 frame sync `0xFF Ex` or an ID3 header before trusting it.
- Missing `Referer`/`Origin` returns "不允许的请求来源".
- Generated files are publicly downloadable with no auth — do not send private text.
- Third-party reverse proxy: it can disappear without notice.

## Links

- [Site](https://edge.text-to-speech.cn)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
