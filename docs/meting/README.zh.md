# Injahow Meting

极简 Meting 接口：`type=url` 直接回 MP3 二进制流，`type=song` 出元数据，`type=lrc` 回歌词。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Injahow Meting](https://api.injahow.cn/meting/) |
| 端点 | `https://api.injahow.cn/meting/?type=<url&#124;song&#124;lrc>&id=<id>` |
| 鉴权 | 无 |
| 免费额度 | 免费，未见公开配额 |
| 门槛 | 免注册 |
| 评级 | 夯 |

## 快速开始

```bash
curl -o song.mp3 'https://api.injahow.cn/meting/?type=url&id=186016'
curl 'https://api.injahow.cn/meting/?type=song&id=186016'
```

```javascript
// <audio> 直接吃 url 模式，不用自己解 JSON
const audio = new Audio('https://api.injahow.cn/meting/?type=url&id=186016');
audio.play();
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `type` | yes | `url`（音频流）、`song`（元数据）、`lrc`（歌词）。 |
| `id` | yes | 歌曲 id。 |
| `server` | no | 来源平台，默认 netease。 |

## 限额

- 直链有时效，播放前现取。
- 单点，没有备用实例。

## 坑

- 封面要用 `type=song` 响应里的封面 id，不是歌曲 id。
- 因为 URL 本身就是音频流，`<audio src>` 直接能用。

## 相关

- [Endpoint](https://api.injahow.cn/meting/)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
