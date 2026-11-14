# 7Timer

面向天文观测的预报：云量、视宁度、透明度。为观星与天文摄影做的天气接口。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [7Timer](https://www.7timer.info/bin/astro.php) |
| 端点 | `GET https://www.7timer.info/bin/astro.php?lon=&lat=&ac=0&unit=metric&output=json` |
| 鉴权 | 无 |
| 免费额度 | 免费，无 key |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
curl 'https://www.7timer.info/bin/astro.php?lon=116.4&lat=39.9&ac=0&unit=metric&output=json'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `lon / lat` | yes | 经纬度，0～2 位小数。 |
| `product` | no | `astro`（默认）、`civil`、`two`（合并）。 |
| `output` | no | `json` 或 `html`。 |

## 限额

- 6 小时更新一次，网格分辨率粗。
- 没有中文。

## 坑

- `seeing` 与 `transparency` 是 1–8 的档位，不是百分比。
- 部分产品线已停更，只用 `astro` 与 `civil`。

## 相关

- [Site](https://www.7timer.info/)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
