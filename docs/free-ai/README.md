# Free.ai

Open-source model pool (Qwen, FLUX, CogVideoX, Kokoro, Whisper) with a free API tier. Anonymous web access is separate from the API, which requires an `sk-free-` key.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Free.ai](https://api.free.ai) |
| Endpoint | `OpenAI-compatible endpoint under https://api.free.ai (key prefix `sk-free-`)` |
| Auth | `Authorization: Bearer sk-free-...` |
| Free tier | 30000 tokens/day on the account; API tier 1000 requests/month at 60 RPM |
| Signup gate | Email |
| Rating | Solid |

## Quick start

```bash
curl https://api.free.ai/v1/chat/completions \
  -H "Authorization: Bearer $FREE_AI_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"qwen-3.6-35b","messages":[{"role":"user","content":"hi"}]}'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `model` | yes | Self-hosted open models such as Qwen 3.6 35B; GPT/Claude/Gemini/Veo are billed from paid balance. |
| `messages` | yes | OpenAI-format messages. |

## Limits

- API free tier: 1000 requests/month, 60 RPM.
- Account: 30000 tokens/day — roughly 300 chats or 30 images.
- One video costs the whole day's token budget and is capped at one per two days.

## Gotchas

- Anonymous web use gives 6000 tokens/day but the API refuses requests without an `sk-free-` key.
- The docs mix a "buy tokens first" flow with a free tier; trust the live console.
- Lifting the video cap starts at $5/month.

## Links

- [Console](https://free.ai)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
