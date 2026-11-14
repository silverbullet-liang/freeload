# Open-Meteo

Forecast, geocoding and air quality as three keyless APIs with open CORS. The cleanest free weather data around, when you can reach it.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Open-Meteo](https://api.open-meteo.com/v1/forecast) |
| Endpoint | `GET https://api.open-meteo.com/v1/forecast?latitude=&longitude=&current=temperature_2m` |
| Auth | None |
| Free tier | Free for non-commercial use, no key |
| Signup gate | None |
| Rating | Top pick |

## Quick start

```bash
curl 'https://api.open-meteo.com/v1/forecast?latitude=39.9&longitude=116.4&current=temperature_2m&timezone=auto'
```

```javascript
const u = new URL('https://api.open-meteo.com/v1/forecast');
u.search = new URLSearchParams({ latitude: 39.9, longitude: 116.4, current: 'temperature_2m', timezone: 'auto' });
console.log(await (await fetch(u)).json());
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `latitude / longitude` | yes | WGS84 decimal degrees. |
| `current` | no | Comma-separated current variables, e.g. `temperature_2m,wind_speed_10m`. |
| `hourly / daily` | no | Time-series variables. |
| `timezone` | no | Use `auto` to get local times. |

## Limits

- Free tier is non-commercial; commercial use requires a subscription.
- No hard request cap published, but be reasonable with polling.

## Gotchas

- Misspelled variable names do not raise an error — they silently return empty arrays.
- Geocoding for Chinese names sometimes resolves to township level; sort by `population` yourself.
- Measured 2026-11-14: `api.open-meteo.com` resolved to OVH 51.81.167.44 and timed out from mainland networks, while the marketing site returned 200. Use your own network or a mirror.

## Links

- [Docs](https://open-meteo.com/en/docs)
- [Geocoding](https://geocoding-api.open-meteo.com/v1/search?name=Beijing)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
