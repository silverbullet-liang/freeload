# GitHub Pages

Static hosting straight from a repository: 1 GB per site, custom domains with automatic HTTPS, and zero configuration for plain HTML.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [GitHub Pages](https://pages.github.com) |
| Endpoint | `git push to the configured branch, or Actions deploy` |
| Auth | GitHub account |
| Free tier | 1 GB site, 100 GB/month soft bandwidth, 10 builds/hour soft limit |
| Signup gate | GitHub account |
| Rating | Excellent |

## Quick start

```bash
git remote add origin git@github.com:you/you.github.io.git
git push -u origin main

# 或走 Actions 部署（不受 10 次/小时构建限制）
```

## Limits

- 1 GB per site and 1 GB per source repository.
- Soft limits: 100 GB/month bandwidth, 10 builds/hour (Actions deployments bypass the build cap).
- Over the line returns 429.

## Gotchas

- Free accounts can only publish from public repositories.
- Commercial sites, e-commerce and SaaS are explicitly forbidden by the terms.
- Access from mainland China is slow and lossy — fine for docs, painful for demos.

## Links

- [Docs](https://pages.github.com)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
