# Cap PoW (backup instance)

A PHP-hosted Cap instance used as a fallback: 5 KB of JS plus 2.7 KB of CSS, fixed component class names, separate token namespace.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Cap 备用实例（cap-pow.wuw.li）](https://cap-pow.wuw.li) |
| Endpoint | `https://cap-pow.wuw.li (cap-pow.js + cap-pow.css + /siteverify)` |
| Auth | None |
| Free tier | Free, no signup |
| Signup gate | None |
| Rating | Solid |

## Quick start

```javascript
// 主实例 3 秒没渲染出验证框，就切这个
// 注意：JS 与 CSS 必须一起引，只引 JS 会得到一个没有样式的按钮
import('/path/to/cap-pow.js');
// <link rel="stylesheet" href="/path/to/cap-pow.css">
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `token` | yes | Token from this instance only. |

## Limits

- Tokens are not interchangeable with captcha.gurl.eu.org.
- Personally maintained public instance — can be shut down.

## Gotchas

- Always send a `channel` field so the backend verifies against the right instance.
- When running both instances, verification failure must reject — never fall through to allow.

## Links

- [Instance](https://cap-pow.wuw.li)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
