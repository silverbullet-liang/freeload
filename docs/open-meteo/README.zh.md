# Open-Meteo

预报、地理编码、空气质量三套接口，全免 key、开放 CORS。免费天气里最干净的，前提是你能连上。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [Open-Meteo](https://api.open-meteo.com/v1/forecast) |
| 端点 | `GET https://api.open-meteo.com/v1/forecast?latitude=&longitude=&current=temperature_2m` |
| 鉴权 | 无 |
| 免费额度 | 非商业免费，无需 key |
| 门槛 | 免注册 |
| 评级 | 夯 |

## 快速开始

```bash
curl 'https://api.open-meteo.com/v1/forecast?latitude=39.9&longitude=116.4&current=temperature_2m&timezone=auto'
```

```javascript
const u = new URL('https://api.open-meteo.com/v1/forecast');
u.search = new URLSearchParams({ latitude: 39.9, longitude: 116.4, current: 'temperature_2m', timezone: 'auto' });
console.log(await (await fetch(u)).json());
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `latitude / longitude` | yes | WGS84 十进制度。 |
| `current` | no | 逗号分隔的实时变量，如 `temperature_2m,wind_speed_10m`。 |
| `hourly / daily` | no | 逐小时 / 逐日变量。 |
| `timezone` | no | 填 `auto` 拿本地时间。 |

## 限额

- 免费档限非商业，商用要订阅。
- 没有公开的硬性次数上限，但别高频轮询。

## 坑

- 变量名拼错不会报错，只会静默返回空数组。
- 中文地名做 geocoding 有时落到乡镇级，自己按 `population` 排序。
- 2026-11-14 实测：`api.open-meteo.com` 解析到 OVH 的 51.81.167.44、大陆直连超时（主站 200），自备网络或换镜像。

## 相关

- [Docs](https://open-meteo.com/en/docs)
- [Geocoding](https://geocoding-api.open-meteo.com/v1/search?name=Beijing)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
