# Paugram NetEase

歌曲详情 + 带时间轴的完整歌词 + 250×250 封面，返回 JSON。不给音频地址，要搭配播放源。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Paugram NetEase](https://api.paugram.com/netease/) |
| 端点 | `https://api.paugram.com/netease/?id=<id>` |
| 鉴权 | 无 |
| 免费额度 | 免费，未见公开配额 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
curl 'https://api.paugram.com/netease/?id=186016'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `id` | yes | 网易云歌曲 id。 |

## 限额

- 没有公开频率限制。

## 坑

- 不返回音频流：要播放得配 Meting 或官方外链。
- 封面只有 250×250，别拉去当全屏背景。

## 相关

- [Endpoint](https://api.paugram.com/netease/)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
