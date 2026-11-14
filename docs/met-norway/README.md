# MET Norway

The Norwegian Meteorological Institute's global forecast as GeoJSON time series. Free and keyless, but it insists on a real User-Agent.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [MET Norway](https://api.met.no/weatherapi/locationforecast/2.0/compact) |
| Endpoint | `GET https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=&lon=` |
| Auth | None, but a descriptive `User-Agent` with contact info is mandatory |
| Free tier | Free, hourly rate limit |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
curl -H 'User-Agent: my-app/1.0 you@example.com' \
  'https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=39.9&lon=116.4'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `lat / lon` | yes | Decimal degrees; up to 4 decimals. |
| `altitude` | no | Meters above sea level. |

## Limits

- Hourly rate limit per client.
- UGC-style scraping without a proper User-Agent gets blocked.

## Gotchas

- Returns GeoJSON: `properties.timeseries[]` with `data.instant.details`.
- Accuracy outside Norway/Scandinavia is acceptable but not great.
- Cache responses — the terms ask you not to re-request the same coordinates constantly.

## Links

- [Docs](https://api.met.no/doc/locationforecast/HowTO)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
