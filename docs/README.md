# API docs

Every listed service has its own doc: endpoint, parameters, free tier, limits, and the traps found during testing. English is the default; each folder also carries a `README.zh.md` in Chinese.

## API

- [CORS proxy (self-hosted path style)](cors-proxy-doubao/) — A path-style CORS proxy: append the full target URL after `/cors/`. All seven common methods work, request bodies and headers pass through untouched, and a `/rate-status` endpoint reports the remaining quota.
- [CORSmirror](corsmirror/) — One-line CORS mirror: put the target after `?url=`, get the body back with permissive CORS headers attached. Runs on Cloudflare Pages, so cached hits are nearly free.
- [AllOrigins](allorigins/) — Long-standing CORS proxy with two modes: `/raw` returns the body untouched, `/get` wraps status code, content type and body in JSON. No key, no signup.
- [quiet-mail](quiet-mail/) — Email for AI agents: create an agent, get a `qmail_` key, send. No email verification, no signup flow, the address is `<agent>@quiet-mail.com`.
- [direct (MX delivery)](direct-mx/) — No provider at all: resolve the recipient domain's MX records and speak SMTP directly on port 25. Zero account, zero config, zero cost — at the price of deliverability.
