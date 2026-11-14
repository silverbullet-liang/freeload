# 豆包跨域代理（自建）

路径式跨域代理：`/cors/` 后面直接拼完整目标地址。七种常见方法全支持，请求体与请求头原样透传，另有 `/rate-status` 查询剩余额度。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [豆包跨域代理（自建）](https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/) |
| 端点 | `ANY https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/cors/<target-url>` |
| 鉴权 | 无 |
| 免费额度 | 每 IP 每天 50 万次请求 + 5GB 流量，UTC 0 点重置 |
| 门槛 | 免注册 |
| 评级 | 夯 |

## 快速开始

```bash
curl 'https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/cors/https://api.github.com/repos/silverbullet-liang/freeload'
```

```javascript
const base = 'https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/cors/';
const res = await fetch(base + 'https://jsonplaceholder.typicode.com/posts/1');
console.log(await res.json());

// POST: body and Content-Type pass through
await fetch(base + 'https://postman-echo.com/post', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ a: 1 }),
});
```

## 返回

```json
{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
}
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `<target-url>` | yes | 完整目标地址，必须带 `http://` 或 `https://`。查询串原样透传；`#` 锚点要先编码。 |

## 限额

- 每 IP 每天 50 万次请求 + 5GB 出流量，两个维度独立计数，任一耗尽返回 429，`reason` 字段标明是 `requests` 还是 `bytes`。
- 上游超时 15 秒。请求体上限 10MB，超出返回 413。
- 内网与回环地址直接拒绝，错误码 `target_forbidden`。
- 额度按 IP 计，共享出口会一起吃同一份额度。

## 坑

- 不支持 WebSocket 与 SSE，流式接口（打字机效果）用不了。
- 上游重定向会被改写成代理路径，原始地址在 `X-Upstream-Location`。
- `set-cookie` 一律剥离，靠 Cookie 维持登录态的接口过不去。
- `content-encoding`、`content-length`、CSP、`X-Frame-Options`、HSTS 同样被剥离或重算。
- 错误体是 JSON：`invalid_target_url`、`target_forbidden`、`payload_too_large`、`rate_limited`、`upstream_error`、`upstream_timeout`。

## 相关

- [Proxy UI & docs](https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/)
- [Quota status endpoint](https://4ketf1jgc1nbd.doubaoapps.com/app/app_17hst8x2js8/rate-status)

---

[← 返回清单](../../README.md) · 最后确认 2026-11-14
