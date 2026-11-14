# 夏柔 API 聚合站

「上千款免费接口」的目录站，每个接口有独立文档页与在线监测。绝大多数接口托管在第三方作者自己的域名上，不是平台自营。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [夏柔 API 聚合站](https://api.aa1.cn/) |
| 端点 | `https://api.aa1.cn/ (directory) — each entry has its own host` |
| 鉴权 | 多数免鉴权，部分要作者自己的 key |
| 免费额度 | 免费；限额由各作者决定 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
# 三个可直接跑的自家接口
curl 'https://api.aa1.cn/api/status-api/index.php'        # {"status":0}
curl -I 'https://api.aa1.cn/api/avatar-emj/?aa1=302'      # 302 → png
curl 'https://api.aa1.cn/api/status-api/list/index.php'   # HTML table, not JSON
```

## 限额

- 没有平台级配额，限额由各作者定。
- 接口存活度参差，接之前先看文档页的状态监测。

## 坑

- 它是「目录 + 文档 + 监测」，不是代理：多数调用直接打到第三方作者域名，如 `api.yeyuannb.xyz`、`api.tinyaii.top`。
- 目录里留着已经死掉的接口：首页推荐的免费 AI 模型中转指向 `openai.1rmb.tk`，该域名已不存在。
- 返回格式混杂：JSON、纯文本，甚至 HTML 表格都有。
- 同一功能常有多个作者版本，质量差别很大，选之前先看调用量。

## 相关

- [Directory](https://api.aa1.cn/)

---

[← 返回清单](../../README.md) · 最后确认 2026-11-04
