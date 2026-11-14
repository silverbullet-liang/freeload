# 中央气象台 nmc.cn

中国气象局官网背后的非公开接口：省市列表、温度曲线、空气质量、实况。

[English →](README.md)

## 一览

| 项目 | 值 |
| :-- | :-- |
| 站点 | [中央气象台 nmc.cn](http://www.nmc.cn/rest/province) |
| 端点 | `http://www.nmc.cn/rest/province  ·  /f/rest/real/{station}  ·  /f/rest/aqi/{station}` |
| 鉴权 | 无 |
| 免费额度 | 免费，非官方 |
| 门槛 | 免注册 |
| 评级 | 人上人 |

## 快速开始

```bash
curl 'http://www.nmc.cn/rest/province'
curl 'http://www.nmc.cn/f/rest/real/54511'
curl 'http://www.nmc.cn/f/rest/aqi/54511'
```

## 参数

| 名称 | 必填 | 说明 |
| :-- | :--: | :-- |
| `province` | no | `/rest/province/{code}` 的省份编码。 |
| `station` | yes | 站点 id，如北京 `54511`。 |

## 限额

- 非官方接口，随时可能改或消失。
- 没有公开配额，行为上要像浏览器。

## 坑

- 实测：`/rest/province` 正常，`/f/rest/real/54511` 结构在但字段全空 —— 只能当兜底，不能当主数据源。
- 要带浏览器 UA 与 Referer。

## 相关

- [Site](http://www.nmc.cn/)

---

[← 返回清单](../../README.md) · 最后确认 2026-10-25
