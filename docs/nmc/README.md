# NMC (中央气象台)

Undocumented endpoints behind the official China Meteorological Administration site: province/city lists, temperature curves, AQI and live observations.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [中央气象台 nmc.cn](http://www.nmc.cn/rest/province) |
| Endpoint | `http://www.nmc.cn/rest/province  ·  /f/rest/real/{station}  ·  /f/rest/aqi/{station}` |
| Auth | None |
| Free tier | Free, unofficial |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
curl 'http://www.nmc.cn/rest/province'
curl 'http://www.nmc.cn/f/rest/real/54511'
curl 'http://www.nmc.cn/f/rest/aqi/54511'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `province` | no | Province code for `/rest/province/{code}`. |
| `station` | yes | Station id, e.g. `54511` for Beijing. |

## Limits

- Unofficial: routes can change or disappear without notice.
- No published quota; behave like a browser.

## Gotchas

- Measured: `/rest/province` works, but `/f/rest/real/54511` returns the expected shape with all fields empty — treat it as a fallback, never a primary source.
- Send a browser-like User-Agent and Referer.

## Links

- [Site](http://www.nmc.cn/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
