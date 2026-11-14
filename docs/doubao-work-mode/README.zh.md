# 豆包工作模式建站

把豆包「工作模式」的接口暴露到公网，用模型输出来当站点内容与执行层。额度按对话消耗，目前没看到调用次数上限。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [豆包工作模式建站](https://www.doubao.com) |
| 端点 | `Doubao work mode → published HTTP endpoint` |
| 鉴权 | 默认没有，必须自己加 |
| 免费额度 | 消耗豆包工作模式额度；未见明示的调用次数上限 |
| 门槛 | 手机号 |
| 评级 | 顶级 |

## 快速开始

```bash
# 关键不是调用方式，是别裸奔：在服务端先校验自己的 key，再转给模型
curl -X POST https://your-endpoint.example/api \
  -H 'X-Api-Key: your-own-secret' \
  -H 'Content-Type: application/json' \
  -d '{"prompt":"..."}'
```

## 限额

- 没有公开的调用次数上限，唯一的天花板是豆包对话额度。
- 默认不校验 key：谁拿到地址都能烧你额度。

## 坑

- key 放请求头或路径，服务端先比对再转给模型，同时限制请求体长度与单 IP 频率。
- 提示词注入是真实风险：访客能把模型忽悠着越过你设的指令。
- 横向对比：百度秒哒按「秒点」扣且 7 天过期；扣子官方写明 API 累计 500 次封顶；豆包只消耗对话额度，所以三者里最好用。

## 相关

- [Doubao](https://www.doubao.com)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
