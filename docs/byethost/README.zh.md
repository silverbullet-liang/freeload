# ByetHost

免费 PHP 主机，NVMe 存储、有 cron、带 Softaculous —— 纸面比 InfinityFree 强，操作体验差得多。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [ByetHost](https://byet.host) |
| 端点 | `FTP / VistaPanel + MySQL 8, PHP 8.3` |
| 鉴权 | 邮箱 |
| 免费额度 | 5GB NVMe、不限带宽、无限数据库、有 cron |
| 门槛 | 邮箱 |
| 评级 | 人上人 |

## 快速开始

```bash
# FTP 上传；cron 在 VistaPanel 里配
lftp -u $USER,$PASS ftp://ftpupload.net -e 'mirror -R ./site /htdocs; bye'
```

## 限额

- 一个账号只给一个 hosting account。
- 单文件 10MB。
- 免费档切 PHP 版本要先升级。

## 坑

- 账号名与密码创建时只显示一次，丢了只能重置。
- VistaPanel 确实难用，做好耗时间的准备。
- 与 InfinityFree 同属 iFastNet，底层资源限制类似。
- 自定义域名要自己配 DNS。

## 相关

- [Site](https://byet.host)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
