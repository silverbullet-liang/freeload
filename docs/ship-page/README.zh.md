# ship.page

匿名静态部署：POST 一个文件，几秒出链接。匿名 30 天、免费账号 90 天、$4/月永久。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [ship.page](https://ship.page) |
| 端点 | `POST https://api.ship.page/upload (multipart: file)` |
| 鉴权 | 匿名部署无需鉴权 |
| 免费额度 | 匿名 30 天，免费账号 90 天 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
curl -F 'file=@index.html' https://api.ship.page/upload
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `file` | yes | 单个 HTML（10MB）或 ZIP（25MB、100 个文件），也可整个文件夹。 |

## 限额

- 单个 HTML 10MB，ZIP 25MB 且最多 100 个文件。
- 每 IP 每分钟 10 次部署。
- 自定义域名与原地更新都是 Pro 才有（$4/月）。

## 坑

- 部署域名实际落在 `*.ship.place`，文档里写的 shipped.run / shipped.page 已过时。
- 免费档链接没有密码保护，47 位熵猜不到，但属于公开可见。
- 过期后 30 天内可以 restore。
- 会注入一个徽章（客户端注入，非必现），可用注入的 CSS 去掉。

## 相关

- [Site](https://ship.page)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
