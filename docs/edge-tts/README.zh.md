# edge.text-to-speech.cn

免登录的 Edge TTS 代理：322 个音色、142 个 locale，一次 POST 出 MP3 与逐句 SRT。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [edge.text-to-speech.cn](https://edge.text-to-speech.cn) |
| 端点 | `POST https://edge.text-to-speech.cn/generate.php` |
| 鉴权 | 无鉴权，但必须先取首页的 `csrf-token`，并带 `Referer` 或 `Origin` |
| 免费额度 | 免费，未见公开配额 |
| 门槛 | 免注册 |
| 评级 | 夯 |

## 快速开始

```bash
TOKEN=$(curl -s https://edge.text-to-speech.cn/ | grep -o 'csrf-token" content="[^"]*' | cut -d'"' -f3)
curl -X POST https://edge.text-to-speech.cn/generate.php \
  -H "X-CSRF-Token: $TOKEN" -H 'Referer: https://edge.text-to-speech.cn/' \
  -F 'text=你好' -F 'voice=zh-CN-XiaoxiaoNeural'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `text` | yes | 要合成的文本。 |
| `voice` | yes | 音色 id，如 `zh-CN-XiaoxiaoNeural`。非法 id 也会返回 200，见坑。 |
| `volume / rate / pitch` | no | 音量/语速/音调；`volume=0` 会静默产出垃圾文件。 |
| `csrf-token` | yes | 从首页抓的 token。 |

## 限额

- 没有公开频率限制，批量任务自己克制。
- 输出固定为 24kHz / 48kbps 单声道 MP3。

## 坑

- 假成功是最大的坑：非法 voice 或 `volume=0` 也返回 200 带 URL，下到的是 32,315 字节的 HTML（md5 `048a2241792d9efbc94d44a256d40ca4`）。
- 下载后先验 MP3 帧同步 `0xFF Ex` 或 ID3 头，再当音频用。
- 缺 `Referer`/`Origin` 会报「不允许的请求来源」。
- 产物公开可下载、无鉴权，别拿它合成私密内容。
- 第三方逆向封装，随时可能关停。

## 相关

- [Site](https://edge.text-to-speech.cn)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
