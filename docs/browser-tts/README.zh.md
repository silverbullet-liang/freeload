# 浏览器 TTS 三件套

三套前端方案：Web Speech API（系统音色）、DECtalk WASM（1983 年的老引擎）、ResponsiveVoice CDN。不走服务端、不要 key、没有配额。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [浏览器 TTS 三件套](https://developer.mozilla.org/docs/Web/API/SpeechSynthesis) |
| 端点 | `Client-side only: window.speechSynthesis / ResponsiveVoice CDN` |
| 鉴权 | 无 |
| 免费额度 | 不限（跑在用户机器上） |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```javascript
const u = new SpeechSynthesisUtterance('你好，世界');
u.lang = 'zh-CN';
u.rate = 1.05;
speechSynthesis.speak(u);
// voices load asynchronously on some browsers
speechSynthesis.onvoiceschanged = () => console.log(speechSynthesis.getVoices().length);
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `SpeechSynthesisUtterance` | yes | 文本、lang、语速、音调、音色。 |
| `voice` | no | 取自 `speechSynthesis.getVoices()`，各系统差异极大。 |

## 限额

- Web Speech：没有配额，但只能前端用，服务端批量合成用不上。
- DECtalk WASM：仅英文，11025Hz PCM；首次播放必须有用户交互解锁 AudioContext。
- ResponsiveVoice：新版要 key，且仅限非商业。

## 坑

- Safari 长文本会截断，按句切分再送。
- 音色可用性靠运气：同一段代码在 Windows、macOS、Android 上听起来完全不同。

## 相关

- [MDN SpeechSynthesis](https://developer.mozilla.org/docs/Web/API/SpeechSynthesis)
- [ResponsiveVoice](https://responsivevoice.org)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
