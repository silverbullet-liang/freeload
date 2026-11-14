# Free.ai

开源模型池（Qwen、FLUX、CogVideoX、Kokoro、Whisper），有免费 API 档。匿名只能开网页，调 API 必须用 `sk-free-` 开头的 key。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Free.ai](https://api.free.ai) |
| 端点 | `OpenAI-compatible endpoint under https://api.free.ai (key prefix `sk-free-`)` |
| 鉴权 | `Authorization: Bearer sk-free-...` |
| 免费额度 | 账号 30000 token/天；API 免费档 1000 请求/月、60 请求/分钟 |
| 门槛 | 邮箱 |
| 评级 | 人上人 |

## 快速开始

```bash
curl https://api.free.ai/v1/chat/completions \
  -H "Authorization: Bearer $FREE_AI_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"qwen-3.6-35b","messages":[{"role":"user","content":"hi"}]}'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `model` | yes | 自托管的开源模型，如 Qwen 3.6 35B；GPT / Claude / Gemini / Veo 从付费余额扣。 |
| `messages` | yes | OpenAI 格式消息数组。 |

## 限额

- API 免费档：1000 请求/月、60 请求/分钟。
- 账号：30000 token/天，约 300 条对话或 30 张图。
- 生成一条视频要吃掉当天全部 token，且两天才能出 1 条。

## 坑

- 匿名网页是 6000 token/天，但 API 没有 `sk-free-` key 直接拒。
- 官方文档「先买 token 再生成 key」与免费档说明并存，以控制台实际显示为准。
- 解除视频限制最低 $5/月。

## 相关

- [Console](https://free.ai)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
