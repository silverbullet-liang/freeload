# 接口文档

每一条收录的接口都有独立文档：端点、参数、免费额度、限额与实测踩到的坑。英文为默认版本，同目录的 `README.zh.md` 是中文版。

## AI

- [Agnes AI](agnes-ai/README.zh.md) — OpenAI 兼容接口，文本、图片、视频都有。文本不设 token 总量（实际执行 20 RPM），图片最高 4096×4096，视频异步生成且音画同步。
- [FreeTheAI](freetheai/README.zh.md) — 一个 key 串起 114+ 模型，同时兼容 OpenAI、Anthropic 与 Responses 三种格式。主流邮箱注册，每天签到续额度。
- [OpenRouter](openrouter/README.zh.md) — 一个 OpenAI 兼容 key 串起一批带 `:free` 后缀的轮换模型。50 次/天、20 次/分钟；一次性充 $10 后日上限升到 1000。
- [Free.ai](free-ai/README.zh.md) — 开源模型池（Qwen、FLUX、CogVideoX、Kokoro、Whisper），有免费 API 档。匿名只能开网页，调 API 必须用 `sk-free-` 开头的 key。
- [Pollinations](pollinations/README.zh.md) — 不要 key、不要注册：图片和文本都是拼 URL 就能拿，另有 OpenAI 兼容端点。限速按 IP 走，不按账号。

## 云盘

- [123 云盘](123pan/README.zh.md) — 注册送 2TB，上传下载不限速，单文件 100GB，分享能出直链。卡的是流量不是速度。
- [小飞机网盘](feijipan/README.zh.md) — 免费 10GB 起步，签到邀请能堆到 1TB～2TB；宣称永不限速，支持磁力/BT 离线与 WebDAV。
- [蓝奏云](lanzou/README.zh.md) — 总容量不设上限，单文件 100MB，下载体验最舒服：免登录、免验证码、不限速。
- [豆包 AI 云盘](doubao-drive/README.zh.md) — 豆包 APP 内自带的云盘，用来喂文档给助手。2026-06 起正式条款化，5TB 封顶，只收文档与图片。
- [AI 对话当网盘（网页版）](chat-as-drive/README.zh.md) — 网页对话里传附件从不清理：一个会话当一个文件夹，一条消息当一个子文件夹。能搜、能分享，没有累积上限。

## 服务器

- [Cloudflare Pages](cloudflare-pages/README.zh.md) — Cloudflare 边缘的静态托管：静态请求不限带宽、预览部署无限、免费 SSL、不注入自家标识。
- [InfinityFree](infinityfree/README.zh.md) — 免费 PHP + MySQL 主机，5GB 存储、不限带宽、不强制广告。真正的约束是每日 hits 计数，不是磁盘。
- [GitHub Pages](github-pages/README.zh.md) — 从仓库直接出静态站：站点 1GB、自定义域名带自动 HTTPS、纯 HTML 零配置。
- [上码 Upma](upma/README.zh.md) — 国内静态托管，香港 CN2 线路：2 个项目、1GB 流量/月、自定义域名带免费 SSL、免备案。
- [ship.page](ship-page/README.zh.md) — 匿名静态部署：POST 一个文件，几秒出链接。匿名 30 天、免费账号 90 天、$4/月永久。
- [ByetHost](byethost/README.zh.md) — 免费 PHP 主机，NVMe 存储、有 cron、带 Softaculous —— 纸面比 InfinityFree 强，操作体验差得多。
- [豆包工作模式建站](doubao-work-mode/README.zh.md) — 把豆包「工作模式」的接口暴露到公网，用模型输出来当站点内容与执行层。额度按对话消耗，目前没看到调用次数上限。
- [百度秒哒](baidu-miaoda/README.zh.md) — 百度的应用搭建工具。免费额度按「秒点」计，且点数会过期 —— 限制不只是量，还有时间。
- [Coze 扣子](coze/README.zh.md) — 机器人与应用平台，每日资源点不累计，API 调用还有累计硬上限。
- [Kimi CDN](kimi-cdn/README.zh.md) — 在 Kimi 手机 App 里发布单文件 HTML，产物直接落在 Kimi 自用 CDN 上 —— 不买域名、不搭服务器、不备案就有公开地址。

## API

- [edge.text-to-speech.cn](edge-tts/README.zh.md) — 免登录的 Edge TTS 代理：322 个音色、142 个 locale，一次 POST 出 MP3 与逐句 SRT。
- [浏览器 TTS 三件套](browser-tts/README.zh.md) — 三套前端方案：Web Speech API（系统音色）、DECtalk WASM（1983 年的老引擎）、ResponsiveVoice CDN。不走服务端、不要 key、没有配额。
- [米人 API（18 个免费接口）](mir6/README.zh.md) — 个人运营的免费接口集：IP 归属地、手机号归属地、B 站解析、DNS、二维码、语录等。免注册，站方口径日均 36 万次调用。
- [夏柔 API 聚合站](aa1/README.zh.md) — 「上千款免费接口」的目录站，每个接口有独立文档页与在线监测。绝大多数接口托管在第三方作者自己的域名上，不是平台自营。
- [zm.wwoyun.cn](netease-music-api/README.zh.md) — 公共的 NeteaseCloudMusicApi 实例：搜索、直链、详情、歌词全套，路由与知名自托管项目一致。
- [Injahow Meting](meting/README.zh.md) — 极简 Meting 接口：`type=url` 直接回 MP3 二进制流，`type=song` 出元数据，`type=lrc` 回歌词。
- [Paugram NetEase](paugram/README.zh.md) — 歌曲详情 + 带时间轴的完整歌词 + 250×250 封面，返回 JSON。不给音频地址，要搭配播放源。
- [网易云官方外链](netease-outer/README.zh.md) — 一个会 302 到 CDN 的地址，CORS 为 *，从歌曲 id 到可播放的 `<audio>` 最短路径。
- [Open-Meteo](open-meteo/README.zh.md) — 预报、地理编码、空气质量三套接口，全免 key、开放 CORS。免费天气里最干净的，前提是你能连上。
- [wttr.in](wttr/README.zh.md) — 给人在终端看的天气：一个 URL 出文本、Markdown 或 JSON。`format=j1` 给实况加三天逐时。
- [MET Norway](met-norway/README.zh.md) — 挪威气象局的全球预报，GeoJSON 时序。免费免 key，但强制要求真实 User-Agent。
- [7Timer](7timer/README.zh.md) — 面向天文观测的预报：云量、视宁度、透明度。为观星与天文摄影做的天气接口。
- [中央气象台 nmc.cn](nmc/README.zh.md) — 中国气象局官网背后的非公开接口：省市列表、温度曲线、空气质量、实况。
- [小象人机认证](xiaoxiang-turnstile/README.zh.md) — 共享的 Cloudflare Turnstile 实例：用别人的 sitekey 嵌组件、提交 token 校验。不用注册 Cloudflare。
- [Cap PoW 人机验证](cap-pow/README.zh.md) — 开源 PoW 人机验证。官方组件跑在 Cloudflare Workers 上：前端嵌组件算完 PoW 拿 token，服务端校验。不要 key、不要账号。
- [Cap 备用实例（cap-pow.wuw.li）](cap-pow-alt/README.zh.md) — PHP 自建的 Cap 实例，用作兜底：5KB JS + 2.7KB CSS，组件 class 固定，token 与主实例不通用。
- [MyMemory Translation API](mymemory/README.zh.md) — 免 key 翻译，基于翻译记忆库加机器翻译。匿名 5000 字符/天，带邮箱 50000，CAT 工具白名单 150000。
- [豆包跨域代理（自建）](cors-proxy-doubao/README.zh.md) — 路径式跨域代理：`/cors/` 后面直接拼完整目标地址。七种常见方法全支持，请求体与请求头原样透传，另有 `/rate-status` 查询剩余额度。
- [CORSmirror](corsmirror/README.zh.md) — 一行式跨域镜像：`?url=` 后面跟目标地址，返回内容并附带宽松的 CORS 头。部署在 Cloudflare Pages 上，命中边缘缓存时几乎零成本。
- [AllOrigins](allorigins/README.zh.md) — 老牌跨域代理，两种模式：`/raw` 直接回原始内容，`/get` 把状态码、content-type 与正文包进 JSON。免注册、无 key。
- [quiet-mail](quiet-mail/README.zh.md) — 给 AI Agent 用的发信服务：创建 agent 拿 `qmail_` key 就能发。不需要邮箱验证、不需要注册流程，发件地址是 `<agent>@quiet-mail.com`。
- [direct（MX 直投）](direct-mx/README.zh.md) — 完全不用服务商：查收件域的 MX 记录，直连 25 端口说 SMTP。零账号、零配置、零成本，代价是送达率。
