# 接口文档

每一条收录的接口都有独立文档：端点、参数、免费额度、限额与实测踩到的坑。英文为默认版本，同目录的 `README.zh.md` 是中文版。

## API

- [豆包跨域代理（自建）](cors-proxy-doubao/README.zh.md) — 路径式跨域代理：`/cors/` 后面直接拼完整目标地址。七种常见方法全支持，请求体与请求头原样透传，另有 `/rate-status` 查询剩余额度。
- [CORSmirror](corsmirror/README.zh.md) — 一行式跨域镜像：`?url=` 后面跟目标地址，返回内容并附带宽松的 CORS 头。部署在 Cloudflare Pages 上，命中边缘缓存时几乎零成本。
- [AllOrigins](allorigins/README.zh.md) — 老牌跨域代理，两种模式：`/raw` 直接回原始内容，`/get` 把状态码、content-type 与正文包进 JSON。免注册、无 key。
- [quiet-mail](quiet-mail/README.zh.md) — 给 AI Agent 用的发信服务：创建 agent 拿 `qmail_` key 就能发。不需要邮箱验证、不需要注册流程，发件地址是 `<agent>@quiet-mail.com`。
- [direct（MX 直投）](direct-mx/README.zh.md) — 完全不用服务商：查收件域的 MX 记录，直连 25 端口说 SMTP。零账号、零配置、零成本，代价是送达率。
