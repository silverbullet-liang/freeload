# Kimi CDN

在 Kimi 手机 App 里发布单文件 HTML，产物直接落在 Kimi 自用 CDN 上 —— 不买域名、不搭服务器、不备案就有公开地址。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Kimi CDN](https://kimi.moonshot.cn) |
| 端点 | `Kimi mobile app → publish artifact → https://kimi-file.moonshot.cn/...` |
| 鉴权 | Kimi 账号（手机号即可，App 不需要实名） |
| 免费额度 | 未见公开额度；持久性属于现状而非承诺 |
| 门槛 | 手机号 |
| 评级 | 顶级 |

## 快速开始

```bash
# 发布靠手机 App，没有 API。关键是让页面自己把地址打出来：
# 页面里放一个容器，发布后它显示的就是真实 CDN 地址
# <pre id="pageUrl"></pre>
# <script>document.getElementById('pageUrl').textContent = location.href;</script>
```

## 限额

- 地址有 100 多个字符且在 `kimi-file.moonshot.cn` 上，对外发建议先过短链。
- 没有版本概念：改了要重新发布、换新链接。
- 只有手机 App 有发布按钮。

## 坑

- 它能长期活着，是因为官方还没意识到有人在把社区作品当 CDN 占存储、暂时没人治理 —— 这是漏洞窗口，不是条款。重要内容自己留副本。
- 提示词要写死：直接在 markdown 代码块输出单文件 HTML、不要调 Python 工具、不要用 widget，否则产出的东西发布不了。
- 社区没有分享按钮、地址栏只显示标题，所以要在页面里自己把 location.href 打印出来。

## 相关

- [Kimi](https://kimi.moonshot.cn)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
