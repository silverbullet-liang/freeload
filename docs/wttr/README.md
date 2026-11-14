# wttr.in

Weather for humans in the terminal: text, Markdown or JSON from one URL. `format=j1` gives current conditions plus three days of hourly data.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [wttr.in](https://wttr.in/Beijing?format=j1) |
| Endpoint | `GET https://wttr.in/<city>?format=j1` |
| Auth | None |
| Free tier | Free, no documented quota |
| Signup gate | None |
| Rating | Excellent |

## Quick start

```bash
curl 'https://wttr.in/Beijing?format=j1'
curl 'https://wttr.in/?format=%l:+%t'
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `city` | yes | City in the path; URL-encode Chinese names. |
| `format` | no | `j1` = JSON, `3` = plain text, `%l:+%t` = one-liner. |

## Limits

- No SLA; noticeably slow at peak times.
- Large JSON payloads — do not stuff the whole thing into client state.

## Gotchas

- All numeric fields in `j1` are strings — cast before arithmetic.
- Mainland direct access frequently fails (measured curl exit 7 / code 000); use a proxy or mirror.
- The one-liner format is the best part: `?format=%l:+%t` for scripts and status bars.

## Links

- [Site](https://wttr.in/)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
