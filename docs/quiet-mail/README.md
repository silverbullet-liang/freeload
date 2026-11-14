# quiet-mail

Email for AI agents: create an agent, get a `qmail_` key, send. No email verification, no signup flow, the address is `<agent>@quiet-mail.com`.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [quiet-mail](https://quiet-mail.com/) |
| Endpoint | `POST https://api.quiet-mail.com/agents  →  POST https://api.quiet-mail.com/agents/{id}/send` |
| Auth | `Authorization: Bearer qmail_...` on send/read calls; agent creation needs no auth |
| Free tier | Free, advertised as unlimited sending |
| Signup gate | None |
| Rating | Top pick |

## Quick start

```bash
# 1. 开户，key 只出现这一次
curl -X POST https://api.quiet-mail.com/agents \
  -H 'Content-Type: application/json' \
  -d '{"id":"my-agent","name":"My Bot"}'

# 2. 发信
curl -X POST https://api.quiet-mail.com/agents/my-agent/send \
  -H "Authorization: Bearer $API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"to":"you@example.com","subject":"hi","text":"hello from an agent"}'
```

```javascript
const base = 'https://api.quiet-mail.com';
const created = await (await fetch(base + '/agents', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ id: 'my-agent', name: 'My Bot' }),
})).json();

await fetch(`${base}/agents/my-agent/send`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${created.apiKey}` },
  body: JSON.stringify({ to: 'you@example.com', subject: 'hi', text: 'hello' }),
});
```

## Response

```json
{
  "agent": { "id": "my-agent", "email": "my-agent@quiet-mail.com", "createdAt": 1738789200000 },
  "apiKey": "qmail_...",
  "message": "Store your API key securely"
}
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `id` | yes | Agent id on creation; becomes the local part of the address. |
| `name` | no | Display name for the agent. |
| `to` | yes | Recipient address on send. |
| `subject` | yes | Subject line. |
| `text` | yes | Plain-text body. |

## Limits

- Advertised as unlimited sending, but no published rate spec — assume the receiving side may throttle you.
- The API key appears only in the creation response.

## Gotchas

- The sender domain is quiet-mail.com, so SPF/DKIM align with them, not with you — inbox placement depends on their domain reputation.
- Losing the key means creating a new agent; store it in a secret manager or an ignored file.
- Endpoints follow `POST /agents`, `POST /agents/{id}/send`, `GET /agents/{id}/sent`.

## Links

- [Webmail](https://quiet-mail.com/)
- [Base URL](https://api.quiet-mail.com)

---

[← Back to the list](../../README.en.md) · Last checked 2026-11-14
