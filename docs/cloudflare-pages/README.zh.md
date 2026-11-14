# Cloudflare Pages

Cloudflare 边缘的静态托管：静态请求不限带宽、预览部署无限、免费 SSL、不注入自家标识。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Cloudflare Pages](https://pages.cloudflare.com) |
| 端点 | `git push, wrangler pages deploy, or dashboard upload` |
| 鉴权 | 邮箱（Cloudflare 账号）或 GitHub 登录 |
| 免费额度 | 500 次构建/月、单站点 2 万文件、单文件 25MiB、100 个项目 |
| 门槛 | 邮箱 |
| 评级 | 夯 |

## 快速开始

```bash
npm i -g wrangler
wrangler pages deploy ./dist --project-name my-site

# 或直接连 GitHub 仓库，push 即构建
```

## 限额

- 单文件 25MiB，更大的资源必须放 R2。
- 每月 500 次构建，单次构建 20 分钟超时。
- Pages Functions 的请求计入 Workers 配额。
- 新账号头 48 小时不能新建项目。

## 坑

- 静态带宽真的不计量 —— 流量暴涨不会让你掏钱，这在免费主机里少见。
- 自定义域名最多 100 个，证书自动签。
- 不注入广告或标识。

## 相关

- [Dashboard](https://pages.cloudflare.com)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
