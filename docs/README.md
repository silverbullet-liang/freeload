# API docs

Every listed service has its own doc: endpoint, parameters, free tier, limits, and the traps found during testing. English is the default; each folder also carries a `README.zh.md` in Chinese.

## AI

- [Agnes AI](agnes-ai/) — OpenAI-compatible hub covering text, image and video. Text has no token cap (20 RPM enforced), images go up to 4096x4096, video is async and generates audio in sync.
- [FreeTheAI](freetheai/) — 114+ models behind one key, compatible with OpenAI, Anthropic and the Responses format. Sign in with a mainstream mailbox and check in daily.
- [OpenRouter](openrouter/) — A rotating set of `:free` models behind one OpenAI-compatible key. 50 requests/day and 20/minute; a one-time $10 top-up lifts the daily cap to 1000.
- [Free.ai](free-ai/) — Open-source model pool (Qwen, FLUX, CogVideoX, Kokoro, Whisper) with a free API tier. Anonymous web access is separate from the API, which requires an `sk-free-` key.
- [Pollinations](pollinations/) — No key, no signup: images from a URL path, text from a URL path, plus an OpenAI-compatible endpoint. Rate limited per IP rather than per account.

## 云盘

- [123 Pan (123云盘)](123pan/) — 2 TB free on signup, no speed throttle, 100 GB per file, and share links that can expose a direct URL. The catch is traffic, not speed.
- [Feijipan (小飞机网盘)](feijipan/) — 10 GB free that grows to 1-2 TB through check-ins and invites, advertised as never throttled, with magnet/BT offline download and WebDAV.
- [Lanzou Cloud (蓝奏云)](lanzou/) — No total storage cap, 100 MB per file, and the friendliest download experience around: no login, no captcha, no speed limit.
- [Doubao AI Drive](doubao-drive/) — Storage bundled inside the Doubao app for feeding documents to the assistant. Formally specified since June 2026, capped at 5 TB, documents and images only.
- [Chat as a drive (web)](chat-as-drive/) — Upload attachments in a web chat and never clean up: one conversation is a folder, one message is a subfolder. Searchable, shareable, no cumulative cap.

## 服务器

- [Cloudflare Pages](cloudflare-pages/) — Static hosting on Cloudflare's edge: unlimited bandwidth on static requests, unlimited preview deployments, free SSL, no injected branding.
- [InfinityFree](infinityfree/) — Free PHP + MySQL hosting with 5 GB storage, unlimited bandwidth and no forced ads. The real constraint is a daily hit counter, not disk.
- [GitHub Pages](github-pages/) — Static hosting straight from a repository: 1 GB per site, custom domains with automatic HTTPS, and zero configuration for plain HTML.
- [Upma (上码)](upma/) — Chinese static host on Hong Kong CN2: 2 projects, 1 GB traffic per month, custom domains with free SSL, no ICP filing needed.
- [ship.page](ship-page/) — Anonymous static deploy: POST a file, get a live URL in seconds. 30 days anonymous, 90 days on a free account, permanent for $4/month.
- [ByetHost](byethost/) — Free PHP hosting with NVMe storage, cron jobs and Softaculous — more capable than InfinityFree on paper, far more painful to operate.
- [Doubao work mode as a backend](doubao-work-mode/) — Expose a Doubao work-mode endpoint to the public and let the model produce your site's content. Quota burns as conversation usage, with no published call cap.
- [Baidu Miaoda (百度秒哒)](baidu-miaoda/) — Baidu's app builder. Free quota is denominated in "points" that expire weekly, so the limits are about timing as much as volume.
- [Coze (扣子)](coze/) — Bot and app platform with a daily resource-point allowance that does not roll over, and a hard cumulative cap on API calls.
- [Kimi CDN (community artifacts)](kimi-cdn/) — Publish a single-file HTML artifact in the Kimi mobile app and the product lands on Kimi's own CDN — a public URL with no domain, server or ICP filing.

## API

- [edge.text-to-speech.cn](edge-tts/) — A no-login Edge TTS proxy: 322 voices across 142 locales, one POST returns an MP3 plus a per-sentence SRT.
- [Browser TTS trio](browser-tts/) — Three client-side approaches: the Web Speech API (system voices), DECtalk WASM (a 1983 engine), and ResponsiveVoice's CDN. No server, no key, no quota.
- [Mir6 API (18 endpoints)](mir6/) — A personal-run free API collection: IP geolocation, phone attribution, Bilibili parsing, DNS, QR codes, quotes and more. No signup, about 360k calls/day site-wide.
- [Xiarou API hub](aa1/) — A directory of "thousands" of free endpoints with per-interface docs and uptime monitoring. Most endpoints are hosted by third-party authors, not by the platform.
- [NeteaseCloudMusicApi public instance](netease-music-api/) — A public NeteaseCloudMusicApi instance: search, direct links, song detail and lyrics, same routes as the well-known self-hostable project.
- [Injahow Meting](meting/) — A minimal Meting endpoint: `type=url` streams the MP3 itself, `type=song` returns metadata, `type=lrc` returns the lyric file.
- [Paugram NetEase](paugram/) — Song detail, full timestamped lyrics and a 250x250 cover as JSON. No audio URL — pair it with a player source.
- [Netease official outer URL](netease-outer/) — A plain URL that 302s to a CDN stream with `Access-Control-Allow-Origin: *` — the shortest path from a song id to a playable `<audio>`.
- [Open-Meteo](open-meteo/) — Forecast, geocoding and air quality as three keyless APIs with open CORS. The cleanest free weather data around, when you can reach it.
- [wttr.in](wttr/) — Weather for humans in the terminal: text, Markdown or JSON from one URL. `format=j1` gives current conditions plus three days of hourly data.
- [MET Norway](met-norway/) — The Norwegian Meteorological Institute's global forecast as GeoJSON time series. Free and keyless, but it insists on a real User-Agent.
- [7Timer!](7timer/) — Astronomy-oriented forecast: cloud cover, seeing and transparency. The one weather API built for stargazers and astrophotographers.
- [NMC (中央气象台)](nmc/) — Undocumented endpoints behind the official China Meteorological Administration site: province/city lists, temperature curves, AQI and live observations.
- [Xiaoxiang shared Turnstile](xiaoxiang-turnstile/) — A shared Cloudflare Turnstile instance: embed the widget with someone else's sitekey, submit the token, get a verdict. No Cloudflare account needed.
- [Cap PoW (main instance)](cap-pow/) — Open-source proof-of-work CAPTCHA. The official widget runs on Cloudflare Workers: embed it, solve a PoW, verify the token server-side. No key, no account.
- [Cap PoW (backup instance)](cap-pow-alt/) — A PHP-hosted Cap instance used as a fallback: 5 KB of JS plus 2.7 KB of CSS, fixed component class names, separate token namespace.
- [MyMemory Translation API](mymemory/) — Keyless translation backed by a translation memory plus MT. 5000 characters/day anonymously, 50000 with an email, 150000 for whitelisted CAT tools.
- [CORS proxy (self-hosted path style)](cors-proxy-doubao/) — A path-style CORS proxy: append the full target URL after `/cors/`. All seven common methods work, request bodies and headers pass through untouched, and a `/rate-status` endpoint reports the remaining quota.
- [CORSmirror](corsmirror/) — One-line CORS mirror: put the target after `?url=`, get the body back with permissive CORS headers attached. Runs on Cloudflare Pages, so cached hits are nearly free.
- [AllOrigins](allorigins/) — Long-standing CORS proxy with two modes: `/raw` returns the body untouched, `/get` wraps status code, content type and body in JSON. No key, no signup.
- [quiet-mail](quiet-mail/) — Email for AI agents: create an agent, get a `qmail_` key, send. No email verification, no signup flow, the address is `<agent>@quiet-mail.com`.
- [direct (MX delivery)](direct-mx/) — No provider at all: resolve the recipient domain's MX records and speak SMTP directly on port 25. Zero account, zero config, zero cost — at the price of deliverability.
