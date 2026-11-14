# quiet-mail

给 AI Agent 用的发信服务：创建 agent 拿 `qmail_` key 就能发。不需要邮箱验证、不需要注册流程，发件地址是 `<agent>@quiet-mail.com`。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [quiet-mail](https://quiet-mail.com/) |
| 端点 | `POST https://api.quiet-mail.com/agents  →  POST https://api.quiet-mail.com/agents/{id}/send` |
| 鉴权 | 发信与查询带 `Authorization: Bearer qmail_...`；开户本身不需要鉴权 |
| 免费额度 | 免费，官方宣称无限发送 |
| 门槛 | 免注册 |
| 评级 | 夯 |

## 快速开始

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

## 返回

```json
{
  "agent": { "id": "my-agent", "email": "my-agent@quiet-mail.com", "createdAt": 1738789200000 },
  "apiKey": "qmail_...",
  "message": "Store your API key securely"
}
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `id` | yes | 开户时的 agent 标识，会成为发件地址的前缀。 |
| `name` | no | agent 的显示名。 |
| `to` | yes | 发信时的收件地址。 |
| `subject` | yes | 邮件主题。 |
| `text` | yes | 纯文本正文。 |

## 限额

- 官方宣称无限发送，但没有公开频率细则，收件方仍可能限流。
- API key 只在开户响应里出现一次。

## 坑

- 发件域是 quiet-mail.com，SPF/DKIM 对齐的是他们不是你，进不进收件箱取决于对方域的声誉。
- key 丢了只能重新开户，务必存到密钥管理或不入库的文件里。
- 端点结构：`POST /agents`、`POST /agents/{id}/send`、`GET /agents/{id}/sent`。

## 相关

- [Webmail](https://quiet-mail.com/)
- [Base URL](https://api.quiet-mail.com)

---

[← 返回清单](../../README.md) · 最后确认 2026-11-14
