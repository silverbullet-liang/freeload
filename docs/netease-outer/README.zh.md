# 网易云官方外链

一个会 302 到 CDN 的地址，CORS 为 *，从歌曲 id 到可播放的 `<audio>` 最短路径。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [网易云官方外链](https://music.163.com/song/media/outer/url?id={id}.mp3) |
| 端点 | `GET https://music.163.com/song/media/outer/url?id=<id>.mp3` |
| 鉴权 | 无 |
| 免费额度 | 免费无配额，但只有试听/标准音质 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
curl -L -o song.mp3 'https://music.163.com/song/media/outer/url?id=186016.mp3'
```

```javascript
document.querySelector('audio').src =
  'https://music.163.com/song/media/outer/url?id=186016.mp3';
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `id` | yes | 歌曲 id，`.mp3` 后缀是路径的一部分。 |

## 限额

- 链接几十分钟就失效。
- 只有标准/试听音质。

## 坑

- 版权受限的曲子直接 404 或跳到空，要单独处理这种情况。
- 不要 key 不要注册，是音乐方案里最简单、也最弱的一个。

## 相关

- [Example](https://music.163.com/song/media/outer/url?id=186016.mp3)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
