# Pollinations

No key, no signup: images from a URL path, text from a URL path, plus an OpenAI-compatible endpoint. Rate limited per IP rather than per account.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Pollinations](https://image.pollinations.ai/prompt/{prompt}) |
| Endpoint | `GET https://image.pollinations.ai/prompt/{prompt}  ·  GET https://text.pollinations.ai/{prompt}  ·  POST https://text.pollinations.ai/openai` |
| Auth | None |
| Free tier | Unlimited count, throttled by IP: 1 image / 45 s, 1 text / 30 s |
| Signup gate | None |
| Rating | Meh |

## Quick start

```bash
# 图片：直接把提示词拼进路径
curl -o cat.png 'https://image.pollinations.ai/prompt/a%20cat?width=768&height=768&seed=42'

# 文本
curl 'https://text.pollinations.ai/explain%20quicksort'
```

```javascript
const img = `https://image.pollinations.ai/prompt/${encodeURIComponent('a cat wearing sunglasses')}?seed=7`;
document.querySelector('img').src = img;

const txt = await (await fetch('https://text.pollinations.ai/' + encodeURIComponent('explain quicksort'))).text();
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `prompt` | yes | Prompt in the path; URL-encode it. |
| `width / height` | no | Pixel size, capped at 768. |
| `seed` | no | Same seed returns the same image from cache. |
| `model` | no | Text side only; currently GPT-OSS 20B. |

## Limits

- 1 image per 45 s and 1 text request per 30 s per IP; over the line returns 402.
- Images cap at 768x768 and carry the Pollinations logo.
- No uptime commitment.

## Gotchas

- Everything is a GET on a URL, so it works from an `<img>` tag with zero JavaScript.
- Identical URLs hit a cache — vary `seed` if you need a different result.
- The OpenAI-compatible path is `POST https://text.pollinations.ai/openai`, body identical to OpenAI.

## Links

- [Homepage](https://pollinations.ai)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
