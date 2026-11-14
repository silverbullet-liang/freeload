# GitHub Pages

从仓库直接出静态站：站点 1GB、自定义域名带自动 HTTPS、纯 HTML 零配置。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [GitHub Pages](https://pages.github.com) |
| 端点 | `git push to the configured branch, or Actions deploy` |
| 鉴权 | GitHub 账号 |
| 免费额度 | 站点 1GB、软带宽 100GB/月、软构建 10 次/小时 |
| 门槛 | GitHub |
| 评级 | 顶级 |

## 快速开始

```bash
git remote add origin git@github.com:you/you.github.io.git
git push -u origin main

# 或走 Actions 部署（不受 10 次/小时构建限制）
```

## 限额

- 单站点 1GB，源仓库另算 1GB。
- 软限制：带宽 100GB/月、构建 10 次/小时（用 Actions 部署可绕开构建限制）。
- 超限返回 429。

## 坑

- 免费账号只能从公开仓库发布。
- 官方条款明令禁止商业站、电商与 SaaS。
- 国内访问慢且丢包 —— 放文档没问题，做演示很难受。

## 相关

- [Docs](https://pages.github.com)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
