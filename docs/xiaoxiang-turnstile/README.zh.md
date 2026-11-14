# 小象人机认证

共享的 Cloudflare Turnstile 实例：用别人的 sitekey 嵌组件、提交 token 校验。不用注册 Cloudflare。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [小象人机认证](https://xiaoxianghost.42web.io/renji/) |
| 端点 | `https://xiaoxianghost.42web.io/renji/ (form POST → HTML response)` |
| 鉴权 | 无 —— sitekey `0x4AAAAAADfVUwxVYi1RFGI0` 是公开共享的 |
| 免费额度 | 免费，免注册 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
# 校验只回 HTML，没有 JSON API；服务端直连还会被 InfinityFree 的 /aes.js 挑战挡住
# 只能在浏览器里用：页面嵌 data-sitekey，提交表单到它那里
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `cf-turnstile-response` | yes | 组件产出的 token。 |

## 限额

- sitekey 是共享的，别人刷量会连累你一起被限流。
- 只回 HTML，没有 JSON 接口。

## 坑

- 站点跑在 InfinityFree 上，自带 `/aes.js` 反爬挑战，服务端直连拿不到真页面 —— 只能浏览器端用。
- 自己注册 Turnstile 免费额度 100 万次/月，几分钟就能开；认真做站别用共享的。
- 第三方维护，随时可能关停。

## 相关

- [Instance](https://xiaoxianghost.42web.io/renji/)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
