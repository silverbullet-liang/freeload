# OpenRouter

一个 OpenAI 兼容 key 串起一批带 `:free` 后缀的轮换模型。50 次/天、20 次/分钟；一次性充 $10 后日上限升到 1000。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [OpenRouter](https://openrouter.ai) |
| 端点 | `POST https://openrouter.ai/api/v1/chat/completions` |
| 鉴权 | `Authorization: Bearer sk-or-v1-...` |
| 免费额度 | 50 次/天、20 次/分钟；累计充 $10 后 1000 次/天 |
| 门槛 | 邮箱 |
| 评级 | 人上人 |

## 快速开始

```bash
curl https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OR_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"deepseek/deepseek-r1:free","messages":[{"role":"user","content":"hi"}]}'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `model` | yes | 任一带 `:free` 后缀的 id，如 `deepseek/deepseek-r1:free`。`openrouter/free` 会自动路由到可用免费模型。 |
| `messages` | yes | OpenAI 格式消息数组。 |
| `HTTP-Referer / X-Title` | no | 可选的来源标识头，用于排行榜归属。 |

## 限额

- 免费模型 50 次/天、20 次/分钟。
- 失败的请求也计次。
- 余额为负时连 `:free` 模型也直接 402。

## 坑

- 免费模型每周轮换，今天能用的明天可能下架。
- 免费档没有 prompt 缓存，也没有预算控制。
- 免费模型可能拿输入做训练，别传隐私内容。

## 相关

- [Model list](https://openrouter.ai/models?max_price=0)
- [Keys](https://openrouter.ai/keys)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
