# direct（MX 直投）

完全不用服务商：查收件域的 MX 记录，直连 25 端口说 SMTP。零账号、零配置、零成本，代价是送达率。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [direct（MX 直投）](https://datatracker.ietf.org/doc/html/rfc5321) |
| 端点 | `SMTP over TCP/25 to <mx-host-of-recipient-domain>` |
| 鉴权 | 无，全程没有鉴权环节 |
| 免费额度 | 免费（只花自己的出口流量） |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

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

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `to` | yes | 收件地址，域名决定去哪查 MX。 |
| `from` | yes | 信封发件人，最好用你自己控制、且有 SPF 记录的域名。 |

## 限额

- 多数云厂商默认封出站 25 端口，只能在放行的机器上跑。
- 没有队列与重试，greylisting 的 4xx 要自己退避重试。
- 送达率完全取决于你自己域名的 SPF/DKIM/PTR 声誉。

## 坑

- 按优先级取前两个 MX，一个失败换下一个。
- 很多接收方对新发件人做 greylisting，第一次回 4xx 属正常，几分钟后重试。
- 没有 DKIM，Gmail 与 Outlook 大概率判垃圾或静默丢弃。
- 别伪造发件域，现在多数接收方会反查 A/PTR 并直接拒收。

## 相关

- [RFC 5321 (SMTP)](https://datatracker.ietf.org/doc/html/rfc5321)
- [RFC 7208 (SPF)](https://datatracker.ietf.org/doc/html/rfc7208)

---

[← 返回清单](../../README.md) · 最后确认 2026-11-14
