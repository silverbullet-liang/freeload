# OpenRouter

A rotating set of `:free` models behind one OpenAI-compatible key. 50 requests/day and 20/minute; a one-time $10 top-up lifts the daily cap to 1000.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [OpenRouter](https://openrouter.ai) |
| Endpoint | `POST https://openrouter.ai/api/v1/chat/completions` |
| Auth | `Authorization: Bearer sk-or-v1-...` |
| Free tier | 50 requests/day, 20/min; 1000/day after a lifetime $10 top-up |
| Signup gate | Email |
| Rating | Solid |

## Quick start

```bash
curl https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OR_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"deepseek/deepseek-r1:free","messages":[{"role":"user","content":"hi"}]}'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `model` | yes | Any id ending in `:free`, e.g. `deepseek/deepseek-r1:free`. `openrouter/free` auto-routes to an available free model. |
| `messages` | yes | OpenAI-format messages. |
| `HTTP-Referer / X-Title` | no | Optional attribution headers used on the leaderboard. |

## Limits

- 50 requests/day and 20 requests/minute on free models.
- Failed requests still count toward the daily cap.
- Negative balance returns 402 even for `:free` models.

## Gotchas

- The free roster rotates weekly; a model that works today can be delisted tomorrow.
- No prompt caching or budget controls on the free tier.
- Free models may train on your inputs — do not send anything private.

## Links

- [Model list](https://openrouter.ai/models?max_price=0)
- [Keys](https://openrouter.ai/keys)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
