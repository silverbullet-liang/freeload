# ByetHost

Free PHP hosting with NVMe storage, cron jobs and Softaculous — more capable than InfinityFree on paper, far more painful to operate.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [ByetHost](https://byet.host) |
| Endpoint | `FTP / VistaPanel + MySQL 8, PHP 8.3` |
| Auth | Email |
| Free tier | 5 GB NVMe, unlimited bandwidth, unlimited databases, cron jobs |
| Signup gate | Email |
| Rating | Solid |

## Quick start

```bash
# FTP 上传；cron 在 VistaPanel 里配
lftp -u $USER,$PASS ftp://ftpupload.net -e 'mirror -R ./site /htdocs; bye'
```

## Limits

- One hosting account per user.
- 10 MB per file.
- Switching PHP versions requires an upgrade on the free tier.

## Gotchas

- Account name and password are shown exactly once at creation — losing them means a reset.
- VistaPanel is genuinely bad UX; budget time for it.
- Same parent (iFastNet) as InfinityFree, so the underlying resource limits are similar.
- Custom domains need manual DNS setup.

## Links

- [Site](https://byet.host)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
