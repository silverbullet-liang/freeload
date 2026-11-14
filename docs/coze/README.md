# Coze (扣子)

Bot and app platform with a daily resource-point allowance that does not roll over, and a hard cumulative cap on API calls.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Coze 扣子](https://www.coze.cn) |
| Endpoint | `https://api.coze.com (bot chat / workflow run)` |
| Auth | `Authorization: Bearer <personal access token>` |
| Free tier | 500 resource points/day (no rollover); API capped at 500 cumulative calls |
| Signup gate | Phone number |
| Rating | Meh |

## Quick start

```bash
curl https://api.coze.com/open_api/v2/chat \
  -H "Authorization: Bearer $COZE_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"bot_id":"7xxxx","user_id":"u1","query":"hi","stream":false}'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `bot_id` | yes | Target bot id. |
| `user_id` | yes | Caller identity string you define. |
| `query` | yes | User message. |

## Limits

- 500 resource points per day, expiring at midnight.
- API usage is capped at 500 cumulative calls — this is the ceiling that actually stops projects.

## Gotchas

- The web builder is far more generous than the API; do not assume the API cap scales with points.
- Cumulative means it never resets — plan for a self-hosted fallback if you need volume.

## Links

- [Site](https://www.coze.cn)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
