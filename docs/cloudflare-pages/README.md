# Cloudflare Pages

Static hosting on Cloudflare's edge: unlimited bandwidth on static requests, unlimited preview deployments, free SSL, no injected branding.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [Cloudflare Pages](https://pages.cloudflare.com) |
| Endpoint | `git push, wrangler pages deploy, or dashboard upload` |
| Auth | Email (Cloudflare account) or GitHub login |
| Free tier | 500 builds/month, 20k files per site, 25 MiB per file, 100 projects |
| Signup gate | Email |
| Rating | Top pick |

## Quick start

```bash
npm i -g wrangler
wrangler pages deploy ./dist --project-name my-site

# 或直接连 GitHub 仓库，push 即构建
```

## Limits

- 25 MiB per file — larger assets must live in R2.
- 500 builds per month, 20-minute build timeout.
- Pages Functions requests count against the Workers quota.
- New accounts cannot create projects for the first 48 hours.

## Gotchas

- Static bandwidth is genuinely unmetered — this is the one free host where a traffic spike will not cost you.
- Custom domains are unlimited (up to 100) with automatic certificates.
- No ads or badges injected.

## Links

- [Dashboard](https://pages.cloudflare.com)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
