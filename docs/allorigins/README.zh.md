# AllOrigins

老牌跨域代理，两种模式：`/raw` 直接回原始内容，`/get` 把状态码、content-type 与正文包进 JSON。免注册、无 key。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [AllOrigins](https://api.allorigins.win/raw?url=https://example.com) |
| 端点 | `GET https://api.allorigins.win/raw?url=<target>  ·  GET https://api.allorigins.win/get?url=<target>` |
| 鉴权 | 无 |
| 免费额度 | 免费，未见公开配额 |
| 门槛 | 免注册 |
| 评级 | NPC |

## 快速开始

```bash
curl -s 'https://api.allorigins.win/raw?url=https%3A%2F%2Fexample.com'

# JSON envelope: { contents, status: { http_code, content_type, ... } }
curl -s 'https://api.allorigins.win/get?url=https%3A%2F%2Fexample.com'
```

```javascript
const r = await fetch('https://api.allorigins.win/get?url=' + encodeURIComponent('https://example.com'));
const j = await r.json();
console.log(j.status.http_code, j.contents.slice(0, 80));
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `url` | yes | 目标地址，需 URL 编码。 |
| `charset` | no | `/raw` 下强制输出编码，如 `utf-8`。 |

## 限额

- 没有公开的频率限制，也没有 SLA。
- 不支持流式与 WebSocket。

## 坑

- 2026-11-14 实测：连续返回 520/522（Cloudflare 回源失败），可用性只能算「碰运气」。
- `/get` 把正文塞成字符串，取 JSON 目标要解析两次。
- 整包缓冲，大响应会超时。

## 相关

- [Homepage](https://allorigins.win/)
- [Raw mode](https://api.allorigins.win/raw?url=https://example.com)

---

[← 返回清单](../../README.md) · 最后确认 2026-11-14
