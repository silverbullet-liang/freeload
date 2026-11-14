# 米人 API（18 个免费接口）

个人运营的免费接口集：IP 归属地、手机号归属地、B 站解析、DNS、二维码、语录等。免注册，站方口径日均 36 万次调用。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [米人 API（18 个免费接口）](https://api.mir6.com/api/bzjiexi) |
| 端点 | `https://api.mir6.com/api/<name>` |
| 鉴权 | 无 |
| 免费额度 | 免费，共享频次限制 |
| 门槛 | 免注册 |
| 评级 | 顶级 |

## 快速开始

```bash
# 四类常见用法
curl 'https://api.mir6.com/api/ip_json?ip=8.8.8.8'
curl 'https://api.mir6.com/api/yulu'
curl 'https://api.mir6.com/api/bzjiexi?url=<bilibili-url>'
curl 'https://api.mir6.com/api/lanzou?url=<lanzou-url>&down=false'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `ip` | no | 用于 `/api/ip_json?ip=`，返回区县级归属地。 |
| `url` | no | 用于 `/api/bzjiexi` 与 `/api/lanzou`，填目标分享链接。 |

## 限额

- 共享池，高峰期限流。
- B 站解析只吃普通视频，番剧/电影/电视剧不行。

## 坑

- 返回结构不统一：有的 `{code,msg,data}`，有的直接给 `text` 字段，逐个看文档页。
- 蓝奏解析对文档里的示例链接返回 `{"code":201,"msg":"所有链接变体均尝试失败"}`，成败取决于蓝奏当前域名。
- 单人运营，别把关键链路只挂它一个。

## 相关

- [Docs](https://api.mir6.com/)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
