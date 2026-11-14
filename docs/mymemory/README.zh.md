# MyMemory Translation API

免 key 翻译，基于翻译记忆库加机器翻译。匿名 5000 字符/天，带邮箱 50000，CAT 工具白名单 150000。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [MyMemory Translation API](https://api.mymemory.translated.net/get?q=hello%20world&langpair=en%7Czh-CN) |
| 端点 | `GET https://api.mymemory.translated.net/get?q=<text>&langpair=en&#124;zh-CN` |
| 鉴权 | 无；可选 `de=<邮箱>` 提升额度 |
| 免费额度 | 匿名 5000 字符/天，带邮箱 50000 字符/天 |
| 门槛 | 免注册 |
| 评级 | 顶级 |

## 快速开始

```bash
curl 'https://api.mymemory.translated.net/get?q=hello%20world&langpair=en%7Czh-CN&de=you@example.com'
```

```javascript
const u = new URL('https://api.mymemory.translated.net/get');
u.search = new URLSearchParams({ q: 'hello world', langpair: 'en|zh-CN', de: 'you@example.com' });
const j = await (await fetch(u)).json();
console.log(j.responseData.translatedText); // 你好 世界
```

## 返回

```json
{
  "responseData": { "translatedText": "你好 世界", "match": 1 },
  "quotaFinished": false,
  "responseStatus": 200,
  "matches": [ { "quality": 74, "segment": "hello world", "translation": "你好 世界" } ]
}
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `q` | yes | 待译文本，UTF-8，单次上限 500 字节。 |
| `langpair` | yes | `源&#124;目标`，如 `en&#124;zh-CN`；在 HTML 里要编码成 `%7C`。 |
| `de` | no | 你的邮箱 —— 额度翻十倍。 |
| `mt` | no | `1`（默认）含机器翻译，`0` 只用记忆库。 |

## 限额

- 按字符数算不按请求数：匿名 5000/天，带 `de` 50000/天，CAT 工具白名单 150000/天。
- `q` 单次上限 500 字节（中文约 160 字）。
- 超额返回 `responseStatus: 403` 并带 `quotaFinished`。

## 坑

- 语言码用 `zh-CN` / `zh-TW`，别写 `zh`。
- 质量是记忆库水平，专有名词与长句会飘，正式文案别直接用。
- `matches` 数组里能挑质量更高的人工译文，替代机器译文。

## 相关

- [Spec](https://mymemory.translated.net/doc/spec.php)
- [Usage limits](https://mymemory.translated.net/doc/usagelimits.php)

---

[← 返回清单](../../README.md) · 最后确认 2026-11-04
