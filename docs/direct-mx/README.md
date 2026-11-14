# direct (MX delivery)

No provider at all: resolve the recipient domain's MX records and speak SMTP directly on port 25. Zero account, zero config, zero cost — at the price of deliverability.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [direct（MX 直投）](https://datatracker.ietf.org/doc/html/rfc5321) |
| Endpoint | `SMTP over TCP/25 to <mx-host-of-recipient-domain>` |
| Auth | None — no authentication happens at all |
| Free tier | Free (you pay only for your own egress) |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
# 没有 HTTP 端点，用 dig 先看 MX，再手动对话
dig +short MX gmail.com
# 20 gmail-smtp-in.l.google.com.

telnet gmail-smtp-in.l.google.com 25
# 220 mx.google.com ESMTP
# HELO your-host.example
# MAIL FROM:<noreply@your-domain.example>
# RCPT TO:<someone@gmail.com>
# DATA
# ...body...
# .
# QUIT
```

```javascript
// 典型实现（Node，仅示意流程；生产环境需自己处理 4xx 重试）
import net from 'node:net';
import dns from 'node:dns/promises';

const mx = (await dns.resolveMx('gmail.com')).sort((a, b) => a.priority - b.priority)[0].exchange;
const sock = net.connect(25, mx);
const say = (line) => new Promise((ok) => {
  sock.once('data', () => { sock.write(line + '\r\n'); ok(); });
});
await say('HELO your-host.example');
await say('MAIL FROM:<noreply@your-domain.example>');
await say('RCPT TO:<someone@gmail.com>');
await say('DATA');
await say('Subject: hi\r\n\r\nhello\r\n.');
sock.end('QUIT\r\n');
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `to` | yes | Recipient; its domain drives the MX lookup. |
| `from` | yes | Envelope sender, ideally on a domain you control and that publishes SPF. |

## Limits

- Outbound port 25 is blocked by most cloud providers by default — this only works from a host that allows it.
- No batching, no queue: you own retry, backoff and greylisting handling.
- Deliverability depends entirely on your domain's SPF/DKIM/PTR reputation.

## Gotchas

- Try the first two MX hosts in priority order before giving up.
- Many receivers greylist unknown senders: a 4xx is normal on first attempt, retry after a few minutes.
- Without DKIM, Gmail and Outlook will often file it as spam or drop it silently.
- Do not forge the From domain — receivers increasingly check A/PTR and will reject.

## Links

- [RFC 5321 (SMTP)](https://datatracker.ietf.org/doc/html/rfc5321)
- [RFC 7208 (SPF)](https://datatracker.ietf.org/doc/html/rfc7208)

---

[← Back to the list](../../README.en.md) · Last checked 2026-11-14
