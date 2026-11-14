# Lanzou Cloud (蓝奏云)

No total storage cap, 100 MB per file, and the friendliest download experience around: no login, no captcha, no speed limit.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [蓝奏云](https://www.lanzou.com) |
| Endpoint | `Web upload / share page — no official public API` |
| Auth | Phone number |
| Free tier | Unlimited total storage, 100 MB per file |
| Signup gate | Phone number |
| Rating | Solid |

## Quick start

```bash
# 没有官方开放接口。第三方解析靠抓分享页里的 iframe 与 ajaxm.php 参数，随时可能失效
# 官方分享页形如 https://wwxx.lanzouj.com/iXXXXXX（前缀会变）
```

## Limits

- 100 MB per file is a hard ceiling.
- Share domains rotate between lanzou.com / lanzoui / lanzoux / lanzouj.
- APK sharing from the mobile app is restricted on free accounts.

## Gotchas

- If a share link fails, swap the second-level domain letters before assuming the file is gone.
- Moderation is strict on reported content; a blocked link cannot be recovered.
- Third-party direct-link APIs break whenever Lanzou changes its share page — do not hardcode one.

## Links

- [Site](https://www.lanzou.com)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
