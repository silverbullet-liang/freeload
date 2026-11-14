# Pollinations

不要 key、不要注册：图片和文本都是拼 URL 就能拿，另有 OpenAI 兼容端点。限速按 IP 走，不按账号。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Pollinations](https://image.pollinations.ai/prompt/{prompt}) |
| 端点 | `GET https://image.pollinations.ai/prompt/{prompt}  ·  GET https://text.pollinations.ai/{prompt}  ·  POST https://text.pollinations.ai/openai` |
| 鉴权 | 无 |
| 免费额度 | 不限张数，按 IP 限速：图片 45 秒 1 张、文本 30 秒 1 条 |
| 门槛 | 免注册 |
| 评级 | NPC |

## 快速开始

```bash
# 图片：直接把提示词拼进路径
curl -o cat.png 'https://image.pollinations.ai/prompt/a%20cat?width=768&height=768&seed=42'

# 文本
curl 'https://text.pollinations.ai/explain%20quicksort'
```

```javascript
const img = `https://image.pollinations.ai/prompt/${encodeURIComponent('a cat wearing sunglasses')}?seed=7`;
document.querySelector('img').src = img;

const txt = await (await fetch('https://text.pollinations.ai/' + encodeURIComponent('explain quicksort'))).text();
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `prompt` | yes | 提示词写在路径里，需 URL 编码。 |
| `width / height` | no | 像素尺寸，上限 768。 |
| `seed` | no | 同一 seed 命中缓存返回同一张图。 |
| `model` | no | 仅文本侧，目前是 GPT-OSS 20B。 |

## 限额

- 每 IP 图片 45 秒 1 张、文本 30 秒 1 条，超限直接 402。
- 单图最大 768×768，且带 Pollinations logo。
- 没有 uptime 承诺。

## 坑

- 全部是 URL 上的 GET，`<img>` 标签就能用，零 JavaScript。
- 相同 URL 命中缓存，要不同结果就换 `seed`。
- OpenAI 兼容路径是 `POST https://text.pollinations.ai/openai`，body 与 OpenAI 一致。

## 相关

- [Homepage](https://pollinations.ai)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
