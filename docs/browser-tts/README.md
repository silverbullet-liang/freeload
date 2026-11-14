# Browser TTS trio

Three client-side approaches: the Web Speech API (system voices), DECtalk WASM (a 1983 engine), and ResponsiveVoice's CDN. No server, no key, no quota.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [浏览器 TTS 三件套](https://developer.mozilla.org/docs/Web/API/SpeechSynthesis) |
| Endpoint | `Client-side only: window.speechSynthesis / ResponsiveVoice CDN` |
| Auth | None |
| Free tier | Unlimited (runs on the user's machine) |
| Signup gate | None |
| Rating | Solid |

## Quick start

```javascript
const u = new SpeechSynthesisUtterance('你好，世界');
u.lang = 'zh-CN';
u.rate = 1.05;
speechSynthesis.speak(u);
// voices load asynchronously on some browsers
speechSynthesis.onvoiceschanged = () => console.log(speechSynthesis.getVoices().length);
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `SpeechSynthesisUtterance` | yes | Text, lang, rate, pitch, voice. |
| `voice` | no | From `speechSynthesis.getVoices()` — differs wildly per OS. |

## Limits

- Web Speech: no quota, but zero server-side use — it cannot batch-synthesize.
- DECtalk WASM: English only, 11025 Hz PCM; requires a user gesture to unlock AudioContext.
- ResponsiveVoice: newer versions require a key and are non-commercial only.

## Gotchas

- Safari truncates long utterances — split text into sentences.
- Voice availability is a lottery: the same code sounds completely different on Windows, macOS and Android.

## Links

- [MDN SpeechSynthesis](https://developer.mozilla.org/docs/Web/API/SpeechSynthesis)
- [ResponsiveVoice](https://responsivevoice.org)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
