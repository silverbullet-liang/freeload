# wttr.in

给人在终端看的天气：一个 URL 出文本、Markdown 或 JSON。`format=j1` 给实况加三天逐时。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [wttr.in](https://wttr.in/Beijing?format=j1) |
| 端点 | `GET https://wttr.in/<city>?format=j1` |
| 鉴权 | 无 |
| 免费额度 | 免费，未见公开配额 |
| 门槛 | 免注册 |
| 评级 | 顶级 |

## 快速开始

```bash
curl 'https://wttr.in/Beijing?format=j1'
curl 'https://wttr.in/?format=%l:+%t'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `city` | yes | 城市写在路径里，中文要 URL 编码。 |
| `format` | no | `j1` = JSON、`3` = 纯文本、`%l:+%t` = 一行式。 |

## 限额

- 没有 SLA，高峰期明显变慢。
- JSON 体积大，别整包塞进前端状态。

## 坑

- `j1` 里所有数值都是字符串，运算前先转。
- 大陆直连经常失败（实测 curl 返回 000），要自备代理或镜像。
- 一行式格式最好用：`?format=%l:+%t`，塞脚本和状态栏都合适。

## 相关

- [Site](https://wttr.in/)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
