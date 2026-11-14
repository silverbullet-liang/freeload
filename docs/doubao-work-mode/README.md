# Doubao work mode as a backend

Expose a Doubao work-mode endpoint to the public and let the model produce your site's content. Quota burns as conversation usage, with no published call cap.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [豆包工作模式建站](https://www.doubao.com) |
| Endpoint | `Doubao work mode → published HTTP endpoint` |
| Auth | None by default — must be added yourself |
| Free tier | Burns Doubao work-mode quota; no published per-call ceiling |
| Signup gate | Phone number |
| Rating | Excellent |

## Quick start

```bash
# 关键不是调用方式，是别裸奔：在服务端先校验自己的 key，再转给模型
curl -X POST https://your-endpoint.example/api \
  -H 'X-Api-Key: your-own-secret' \
  -H 'Content-Type: application/json' \
  -d '{"prompt":"..."}'
```

## Limits

- No published per-call limit — the only ceiling is your Doubao conversation quota.
- No key check by default: anyone who finds the URL can burn your quota.

## Gotchas

- Put a key in a header or path and verify server-side before forwarding; also cap body length and per-IP rate.
- Prompt injection is the real risk: a visitor can talk the model past your instructions.
- Comparison: Baidu Miaoda bills in "points" that expire in 7 days; Coze caps API calls at 500 cumulative. Doubao only burns conversation quota, which is why it is the most usable of the three.

## Links

- [Doubao](https://www.doubao.com)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
