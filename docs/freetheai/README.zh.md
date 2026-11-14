# FreeTheAI

一个 key 串起 114+ 模型，同时兼容 OpenAI、Anthropic 与 Responses 三种格式。主流邮箱注册，每天签到续额度。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [FreeTheAI](https://api.freetheai.org/v1/models) |
| 端点 | `POST https://api.freetheai.org/v1/chat/completions` |
| 鉴权 | 邮箱注册后拿 key，请求带 `Authorization: Bearer <key>` |
| 免费额度 | 每天在 freetheai.org 签到续额度，UTC 零点清零 |
| 门槛 | 邮箱 |
| 评级 | 顶级 |

## 快速开始

```bash
curl https://api.freetheai.org/v1/models -H "Authorization: Bearer $FTA_KEY"

curl https://api.freetheai.org/v1/chat/completions \
  -H "Authorization: Bearer $FTA_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"glm-5.3","messages":[{"role":"user","content":"hi"}]}'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `model` | yes | 取 `GET /v1/models` 返回的任一 id —— GLM 5.3、Kimi K3、MiniMax M3、DeepSeek 等。 |
| `messages` | yes | OpenAI 格式消息数组。 |

## 限额

- 日上限官方不公布（原文「limits remain server-owned」），第三方口径约 50 次/天。
- 断签当天额度即停，补签后恢复。

## 坑

- 旧域名 `api.freetheai.xyz` 与 Discord 的 `/signup`、`/checkin` 全部作废，别照着老教程走。
- 只收 Gmail / Outlook 这类主流邮箱，临时邮箱被拒。
- `/v1/models` 不带 key 返回 401 属正常，这是探活方式，不是服务挂了。
- 付费充值只走加密货币钱包。

## 相关

- [Signup & daily check-in](https://freetheai.org)
- [Model list](https://api.freetheai.org/v1/models)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
