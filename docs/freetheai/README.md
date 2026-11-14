# FreeTheAI

114+ models behind one key, compatible with OpenAI, Anthropic and the Responses format. Sign in with a mainstream mailbox and check in daily.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [FreeTheAI](https://api.freetheai.org/v1/models) |
| Endpoint | `POST https://api.freetheai.org/v1/chat/completions` |
| Auth | `Authorization: Bearer <key>` obtained after email signup |
| Free tier | Daily quota refreshed by check-in at freetheai.org (UTC midnight) |
| Signup gate | Email |
| Rating | Excellent |

## Quick start

```bash
curl https://api.freetheai.org/v1/models -H "Authorization: Bearer $FTA_KEY"

curl https://api.freetheai.org/v1/chat/completions \
  -H "Authorization: Bearer $FTA_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"glm-5.3","messages":[{"role":"user","content":"hi"}]}'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `model` | yes | Any id from `GET /v1/models` — GLM 5.3, Kimi K3, MiniMax M3, DeepSeek, and more. |
| `messages` | yes | OpenAI-format messages. |

## Limits

- Daily cap is not published ("limits remain server-owned"); third parties report roughly 50 requests/day.
- Missing a day's check-in stops the quota until you check in again.

## Gotchas

- The old `api.freetheai.xyz` domain and the Discord `/signup` `/checkin` commands are dead — do not follow old tutorials.
- Only mainstream mailboxes (Gmail, Outlook) are accepted; disposable addresses are rejected.
- `/v1/models` returns 401 without a key — that is the liveness check, not an outage.
- Paid top-ups go through crypto wallets only.

## Links

- [Signup & daily check-in](https://freetheai.org)
- [Model list](https://api.freetheai.org/v1/models)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
