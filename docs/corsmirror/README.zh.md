# CORSmirror

一行式跨域镜像：`?url=` 后面跟目标地址，返回内容并附带宽松的 CORS 头。部署在 Cloudflare Pages 上，命中边缘缓存时几乎零成本。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [CORSmirror](https://corsmirror.com/v1?url=https://example.com) |
| 端点 | `GET https://corsmirror.com/v1?url=<target-url>` |
| 鉴权 | 无 |
| 免费额度 | 免费，未见公开配额说明 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
curl -s 'https://corsmirror.com/v1?url=https://example.com' | head -5
```

```javascript
const r = await fetch('https://corsmirror.com/v1?url=https://example.com');
console.log(r.headers.get('access-control-allow-origin')); // *
console.log(await r.text());
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `url` | yes | 目标地址，必须可公开访问。 |

## 限额

- 只支持 GET 与 HEAD（`Allow: GET, HEAD`），POST/PUT/DELETE 返回 405。
- 没有公开的频率限制，只能当尽力而为的服务用。
- Cloudflare 边缘缓存会返回旧副本，注意 `cf-cache-status` 与 `age`。

## 坑

- 上游鉴权只能靠普通请求头，Cookie 不会带过去。
- 响应会被缓存，时效性强的接口看起来会「冻住」。
- 可自建：仓库是 Cloudflare Pages worker，自己部署一份就不依赖第三方。

## 相关

- [Homepage](https://corsmirror.com/)
- [Source](https://github.com/corsmirror/corsmirror-cf)

---

[← 返回清单](../../README.md) · 最后确认 2026-11-14
