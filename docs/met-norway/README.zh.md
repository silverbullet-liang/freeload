# MET Norway

挪威气象局的全球预报，GeoJSON 时序。免费免 key，但强制要求真实 User-Agent。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [MET Norway](https://api.met.no/weatherapi/locationforecast/2.0/compact) |
| 端点 | `GET https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=&lon=` |
| 鉴权 | 无鉴权，但必须带可识别的 `User-Agent`（含联系方式） |
| 免费额度 | 免费，有小时级限流 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
curl -H 'User-Agent: my-app/1.0 you@example.com' \
  'https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=39.9&lon=116.4'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `lat / lon` | yes | 十进制度，最多 4 位小数。 |
| `altitude` | no | 海拔米数。 |

## 限额

- 按客户端做小时级限流。
- 不带合规 User-Agent 的抓取会被封。

## 坑

- 返回 GeoJSON：数据在 `properties.timeseries[].data.instant.details`。
- 挪威之外的精度一般，能用但别当权威。
- 要缓存，条款明确不希望反复拉同一坐标。

## 相关

- [Docs](https://api.met.no/doc/locationforecast/HowTO)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
