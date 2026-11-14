# InfinityFree

免费 PHP + MySQL 主机，5GB 存储、不限带宽、不强制广告。真正的约束是每日 hits 计数，不是磁盘。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [InfinityFree](https://infinityfree.com) |
| 端点 | `FTP / file manager + MySQL, PHP 8.3/8.4` |
| 鉴权 | 邮箱（免费子域或自带域名） |
| 免费额度 | 5GB 磁盘、每日 5 万 hits、单用户可开 3 个 hosting account |
| 门槛 | 邮箱 |
| 评级 | 夯 |

## 快速开始

```bash
# FTP 上传即可，无 CLI 部署
lftp -u $USER,$PASS ftp://ftpupload.net -e 'mirror -R ./site /htdocs; bye'
```

## 限额

- 每日 50,000 hits，一个文件请求算一次 —— 一页 11 个资源就是 11 次，约合 4,500 浏览量/天。
- 30,000 inode；单文件 10MB。
- PHP 执行约 10 秒；免费档无 SSH、无 cron。
- 超限自动暂停约 24 小时。

## 坑

- 所有页面都注入 `/aes.js` 并触发一次二次导航 —— 既吃 hits 又拖首屏。
- 只支持 HTTP/1.1，没有多路复用，浏览器 6 连接上限。
- 长期无访问会停用，记得偶尔登录。
- 有因「不允许的文件类型」整站被删的先例，务必异地备份。

## 相关

- [Site](https://infinityfree.com)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
