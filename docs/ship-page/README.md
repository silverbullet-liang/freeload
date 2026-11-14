# ship.page

Anonymous static deploy: POST a file, get a live URL in seconds. 30 days anonymous, 90 days on a free account, permanent for $4/month.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [ship.page](https://ship.page) |
| Endpoint | `POST https://api.ship.page/upload (multipart: file)` |
| Auth | None for anonymous deploys |
| Free tier | 30 days anonymous, 90 days with a free account |
| Signup gate | None |
| Rating | Solid |

## Quick start

```bash
curl -F 'file=@index.html' https://api.ship.page/upload
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `file` | yes | Single HTML (10 MB) or ZIP (25 MB, up to 100 files), or a folder. |

## Limits

- 10 MB per HTML file, 25 MB per ZIP with at most 100 files.
- 10 deploys per minute per IP.
- Custom domains and in-place updates are Pro-only ($4/month).

## Gotchas

- Deployed domains resolve under `*.ship.place` — older docs mentioning shipped.run / shipped.page are stale.
- Links carry no password protection on the free tier; ~47 characters of entropy, so not guessable, but public.
- Expired deploys can be restored within 30 days.
- A badge is injected client-side; it can be removed with injected CSS.

## Links

- [Site](https://ship.page)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
