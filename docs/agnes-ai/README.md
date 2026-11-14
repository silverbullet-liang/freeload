# Agnes AI

OpenAI-compatible hub covering text, image and video. Text has no token cap (20 RPM enforced), images go up to 4096x4096, video is async and generates audio in sync.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Agnes AI](https://apihub.agnes-ai.com/v1) |
| Endpoint | `POST https://apihub.agnes-ai.com/v1/chat/completions` |
| Auth | `Authorization: Bearer <key>` — key shown in full only once at creation |
| Free tier | Free tier with per-minute caps instead of token quotas |
| Signup gate | Email |
| Rating | Top pick |

## Quick start

```bash
curl https://apihub.agnes-ai.com/v1/chat/completions \
  -H "Authorization: Bearer $AGNES_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"agnes-2.5-flash","messages":[{"role":"user","content":"你好"}]}'
```

```javascript
const r = await fetch('https://apihub.agnes-ai.com/v1/chat/completions', {
  method: 'POST',
  headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({ model: 'agnes-2.5-flash', messages: [{ role: 'user', content: '你好' }] }),
});
console.log(await r.json());
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `model` | yes | `agnes-2.5-flash` / `agnes-2.0-flash` for text; `agnes-image-2.0-flash` / `agnes-image-2.1-flash` for images; `agnes-video-v2.0` for video. |
| `messages` | yes | Standard OpenAI message array. |
| `stream` | no | SSE streaming, same as OpenAI. |

## Limits

- Text: 20 RPM actually enforced (the console allows 30 to start, only 20 execute).
- Image: 1K 20 RPM, 2K 10 RPM, 3K 1 RPM, 4K 1 RPM.
- Video: 1 RPM; one clip costs 3-5 requests end to end, so queueing is normal at peak.
- Overshoot throttles rather than bans.

## Gotchas

- Two different RPM numbers are published (allowed vs actually executed) — plan against the lower one.
- Peak hours compress a 1M context window to 512K.
- Free policy can change without notice.
- Mainland mirror exists at `apihub.agnes-ai.cn/v1`.

## Links

- [Console](https://apihub.agnes-ai.com/v1)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
