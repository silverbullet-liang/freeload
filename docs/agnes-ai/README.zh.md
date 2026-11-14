# Agnes AI

OpenAI 兼容接口，文本、图片、视频都有。文本不设 token 总量（实际执行 20 RPM），图片最高 4096×4096，视频异步生成且音画同步。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Agnes AI](https://apihub.agnes-ai.com/v1) |
| 端点 | `POST https://apihub.agnes-ai.com/v1/chat/completions` |
| 鉴权 | `Authorization: Bearer <key>`，key 只在创建时完整显示一次 |
| 免费额度 | 免费档按每分钟次数限制，不设 token 总量 |
| 门槛 | 邮箱 |
| 评级 | 夯 |

## 快速开始

```bash
curl https://apihub.agnes-ai.com/v1/chat/completions \
  -H "Authorization: Bearer $AGNES_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"agnes-2.5-flash","messages":[{"role":"user","content":"你好"}]}'
```

```javascript
const r = await fetch('https://apihub.agnes-ai.com/v1/chat/completions', {
  method: 'POST',
  headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({ model: 'agnes-2.5-flash', messages: [{ role: 'user', content: '你好' }] }),
});
console.log(await r.json());
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `model` | yes | 文本 `agnes-2.5-flash` / `agnes-2.0-flash`；图片 `agnes-image-2.0-flash` / `agnes-image-2.1-flash`；视频 `agnes-video-v2.0`。 |
| `messages` | yes | 标准 OpenAI 消息数组。 |
| `stream` | no | SSE 流式，与 OpenAI 一致。 |

## 限额

- 文本：实际执行 20 RPM（面板允许发起 30，只有 20 会执行）。
- 图片：1K 20 RPM、2K 10 RPM、3K 1 RPM、4K 1 RPM。
- 视频：1 RPM；生成一条实际要 3～5 次请求，高峰排队属正常。
- 超额只限速不封号。

## 坑

- 官方给了两套 RPM 数字（允许发起 / 实际执行），按小的那套做计划。
- 高峰期 1M 上下文会被压到 512K。
- 免费政策官方保留随时调整的权利。
- 国内另有镜像 `apihub.agnes-ai.cn/v1`。

## 相关

- [Console](https://apihub.agnes-ai.com/v1)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
