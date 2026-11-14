# Chat as a drive (web)

Upload attachments in a web chat and never clean up: one conversation is a folder, one message is a subfolder. Searchable, shareable, no cumulative cap.

[简体中文 →](README.zh.md)

## At a glance

| Item | Value |
| :-- | :-- |
| Site | [AI 对话当网盘（网页版）](https://chat.deepseek.com) |
| Endpoint | `Any web chat with attachments — DeepSeek, Qwen, Doubao` |
| Auth | Phone number (per platform) |
| Free tier | No cumulative file or conversation limit; per-file caps apply |
| Signup gate | Phone number |
| Rating | Excellent |

## Quick start

```bash
# 没有 API。手动流程：
# 1. 新建会话，命名成「项目名」← 这就是文件夹
# 2. 每条消息传一批文件，正文写关键词 ← 这条消息就是子文件夹，正文就是索引
# 3. 要外发：分享会话 → 勾选具体消息 → 生成公开链接
```

## Limits

- DeepSeek web: up to 50 files per message, 100 MB each.
- Video and installers are rejected; renaming to `.txt` fools the client-side check only.
- Sharing follows the conversation: delete it and the link dies.

## Gotchas

- Search covers conversation titles and message text — put the keywords in the message body, not only in the filename.
- Sharing is message-level, not library-level: tick specific messages to publish only that subfolder.
- Qwen and Doubao have different per-file caps and retention; check the input box hint before relying on them.

## Links

- [DeepSeek](https://chat.deepseek.com)
- [Qwen](https://chat.qwen.ai)

---

[← Back to the list](../../README.en.md) · Last checked 2026-10-25
