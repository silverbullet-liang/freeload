# Cap 备用实例（cap-pow.wuw.li）

PHP 自建的 Cap 实例，用作兜底：5KB JS + 2.7KB CSS，组件 class 固定，token 与主实例不通用。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Cap 备用实例（cap-pow.wuw.li）](https://cap-pow.wuw.li) |
| 端点 | `https://cap-pow.wuw.li (cap-pow.js + cap-pow.css + /siteverify)` |
| 鉴权 | 无 |
| 免费额度 | 免费，免注册 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```javascript
// 主实例 3 秒没渲染出验证框，就切这个
// 注意：JS 与 CSS 必须一起引，只引 JS 会得到一个没有样式的按钮
import('/path/to/cap-pow.js');
// <link rel="stylesheet" href="/path/to/cap-pow.css">
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `token` | yes | 只属于本实例的 token。 |

## 限额

- token 与 captcha.gurl.eu.org 不通用。
- 个人维护的公共实例，随时可能关。

## 坑

- 请求里一定带 `channel`，服务端才知道该找哪个实例校验。
- 两套实例并用时，校验失败必须拒绝，不能穿透成放行。

## 相关

- [Instance](https://cap-pow.wuw.li)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
