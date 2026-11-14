# zm.wwoyun.cn

公共的 NeteaseCloudMusicApi 实例：搜索、直链、详情、歌词全套，路由与知名自托管项目一致。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [zm.wwoyun.cn](https://zm.wwoyun.cn) |
| 端点 | `https://zm.wwoyun.cn/<route>` |
| 鉴权 | 无（公共实例，无登录态） |
| 免费额度 | 免费，未见公开配额 |
| 门槛 | 免注册 |
| 评级 | 夯 |

## 快速开始

```bash
curl 'https://zm.wwoyun.cn/search?keywords=周杰伦'
curl 'https://zm.wwoyun.cn/song/url?id=186016'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `keywords` | yes | `/search` 的搜索词，歌名或歌手。 |
| `id` | yes | `/song/url`、`/lyric` 用，取搜索结果里的歌曲 id。 |

## 限额

- 没有 SLA，别人的服务器。
- 直链数小时后失效。

## 坑

- 别把解析出来的地址写死，播放前现取。
- 部分歌曲只给 30 秒试听，`br` 字段不代表音质承诺。
- 要稳定就自建 NeteaseCloudMusicApi，这个实例适合演示。

## 相关

- [Instance](https://zm.wwoyun.cn)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
