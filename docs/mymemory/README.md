# MyMemory Translation API

Keyless translation backed by a translation memory plus MT. 5000 characters/day anonymously, 50000 with an email, 150000 for whitelisted CAT tools.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [MyMemory Translation API](https://api.mymemory.translated.net/get?q=hello%20world&langpair=en%7Czh-CN) |
| Endpoint | `GET https://api.mymemory.translated.net/get?q=<text>&langpair=en&#124;zh-CN` |
| Auth | None; an optional `de=<email>` raises the quota |
| Free tier | 5000 chars/day anonymous, 50000 chars/day with email |
| Signup gate | None |
| Rating | Excellent |

## Quick start

```bash
curl 'https://api.mymemory.translated.net/get?q=hello%20world&langpair=en%7Czh-CN&de=you@example.com'
```

```javascript
const u = new URL('https://api.mymemory.translated.net/get');
u.search = new URLSearchParams({ q: 'hello world', langpair: 'en|zh-CN', de: 'you@example.com' });
const j = await (await fetch(u)).json();
console.log(j.responseData.translatedText); // 你好 世界
```

## Response

```json
{
  "responseData": { "translatedText": "你好 世界", "match": 1 },
  "quotaFinished": false,
  "responseStatus": 200,
  "matches": [ { "quality": 74, "segment": "hello world", "translation": "你好 世界" } ]
}
```

## Parameters

| Name | Required | Description |
| :-- | :--: | :-- |
| `q` | yes | Text to translate, UTF-8, max 500 bytes. |
| `langpair` | yes | `source&#124;target`, e.g. `en&#124;zh-CN`. Must be URL-encoded as `%7C` in HTML contexts. |
| `de` | no | Your email — raises the quota tenfold. |
| `mt` | no | `1` (default) to include machine translation, `0` for memory only. |

## Limits

- Quota counts characters, not requests: 5000/day anonymous, 50000/day with `de`, 150000/day for whitelisted CAT tools.
- `q` is capped at 500 bytes per call (about 160 Chinese characters).
- Over quota returns `responseStatus: 403` with `quotaFinished`.

## Gotchas

- Use `zh-CN` / `zh-TW`, not `zh`.
- Quality is translation-memory grade: proper nouns and long sentences drift; do not ship it as final copy.
- The `matches` array lets you pick a human segment instead of the MT output when quality is higher.

## Links

- [Spec](https://mymemory.translated.net/doc/spec.php)
- [Usage limits](https://mymemory.translated.net/doc/usagelimits.php)

---

[← Back to the list](../../README.en.md) · Last checked 2026-11-04
