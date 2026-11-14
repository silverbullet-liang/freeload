# 7Timer!

Astronomy-oriented forecast: cloud cover, seeing and transparency. The one weather API built for stargazers and astrophotographers.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [7Timer](https://www.7timer.info/bin/astro.php) |
| Endpoint | `GET https://www.7timer.info/bin/astro.php?lon=&lat=&ac=0&unit=metric&output=json` |
| Auth | None |
| Free tier | Free, no key |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
curl 'https://www.7timer.info/bin/astro.php?lon=116.4&lat=39.9&ac=0&unit=metric&output=json'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `lon / lat` | yes | Coordinates, 0-2 decimal places. |
| `product` | no | `astro` (default), `civil`, `two` for a combined view. |
| `output` | no | `json` or `html`. |

## Limits

- Updates every 6 hours; coarse grid resolution.
- No Chinese localization.

## Gotchas

- `seeing` and `transparency` are 1-8 scales, not percentages.
- Some product lines have been abandoned — stick to `astro` and `civil`.

## Links

- [Site](https://www.7timer.info/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
