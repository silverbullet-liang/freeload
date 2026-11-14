# Coze 扣子

机器人与应用平台，每日资源点不累计，API 调用还有累计硬上限。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Coze 扣子](https://www.coze.cn) |
| 端点 | `https://api.coze.com (bot chat / workflow run)` |
| 鉴权 | `Authorization: Bearer <个人访问令牌>` |
| 免费额度 | 每日 500 资源点（不累计）；API 累计 500 次封顶 |
| 门槛 | 手机号 |
| 评级 | NPC |

## 快速开始

```bash
curl https://api.coze.com/open_api/v2/chat \
  -H "Authorization: Bearer $COZE_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"bot_id":"7xxxx","user_id":"u1","query":"hi","stream":false}'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `bot_id` | yes | 目标 bot 的 id。 |
| `user_id` | yes | 你自己定义的调用方标识。 |
| `query` | yes | 用户消息。 |

## 限额

- 每日 500 资源点，零点清零不累计。
- API 累计 500 次封顶 —— 真正会把项目卡死的是这条。

## 坑

- 网页端额度比 API 宽松得多，别以为点数涨了 API 上限也涨。
- 「累计」意味着永不清零 —— 量大就要提前准备自建方案。

## 相关

- [Site](https://www.coze.cn)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
