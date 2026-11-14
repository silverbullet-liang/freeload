# Cap PoW 人机验证

开源 PoW 人机验证。官方组件跑在 Cloudflare Workers 上：前端嵌组件算完 PoW 拿 token，服务端校验。不要 key、不要账号。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Cap PoW 人机验证](https://captcha.gurl.eu.org) |
| 端点 | `Widget: https://captcha.gurl.eu.org  ·  Verify: POST /siteverify` |
| 鉴权 | 无 |
| 免费额度 | 免费，也可自部署 |
| 门槛 | 免注册 |
| 评级 | 顶级 |

## 快速开始

```javascript
// 前端：引入官方 cap-widget，算完拿 token 交给你的后端
// 后端：POST /siteverify { token, channel } 校验，失败一律拒绝
const r = await fetch('/siteverify', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ token, channel }),
});
if (!(await r.json()).success) throw new Error('captcha failed');
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `token` | yes | 组件算出的 PoW 凭证。 |
| `channel` | yes | 签发实例标识 —— token 不跨实例通用。 |

## 限额

- token 一次性且绑定签发实例。
- CF Workers 实例在部分网络返回 403 —— 必须准备备用实例。

## 坑

- PoW 证明的是「花了算力」，脚本照样能过；它挡低成本刷量，不挡有心人。
- 必须 fail-closed：校验出错就拒，别默认放行。
- 自部署要自己发 challenge 并校验，不是引个 JS 就完事。
- 组件文档在 trycap.dev（旧的 capjs.js.org 已 301 过去）。

## 相关

- [Docs](https://trycap.dev)
- [Instance](https://captcha.gurl.eu.org)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
