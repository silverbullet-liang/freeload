# InfinityFree

Free PHP + MySQL hosting with 5 GB storage, unlimited bandwidth and no forced ads. The real constraint is a daily hit counter, not disk.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [InfinityFree](https://infinityfree.com) |
| Endpoint | `FTP / file manager + MySQL, PHP 8.3/8.4` |
| Auth | Email (free subdomain or your own domain) |
| Free tier | 5 GB disk, 50,000 hits/day, 3 hosting accounts per user |
| Signup gate | Email |
| Rating | Top pick |

## Quick start

```bash
# FTP 上传即可，无 CLI 部署
lftp -u $USER,$PASS ftp://ftpupload.net -e 'mirror -R ./site /htdocs; bye'
```

## Limits

- 50,000 hits/day, where a hit is a file request — a page with 11 assets burns 11, so ~4,500 page views/day.
- 30,000 inodes; 10 MB per file.
- PHP execution ~10 s; no SSH, no cron on the free tier.
- Over quota suspends the site for about 24 hours.

## Gotchas

- Every page is injected with `/aes.js` and triggers a second navigation — that alone eats hits and hurts first paint.
- HTTP/1.1 only: no multiplexing, browser caps at 6 connections.
- Long-idle sites get suspended; log in occasionally.
- There is precedent of whole sites being deleted for "disallowed file types" — keep off-site backups.

## Links

- [Site](https://infinityfree.com)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
