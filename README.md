# diansou-mcp — Telegram Search & Authenticity Audit MCP Server
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-diansou-org-diansou-mcp-9915ab36/badge.svg)](https://www.tensorblock.co/mcp/servers/github-diansou-org-diansou-mcp-9915ab36)


**English** · [中文](#中文) · [Русский](#русский)

A **zero-dependency, zero-API-key** [Model Context Protocol (MCP)](https://modelcontextprotocol.io) server that lets Claude Desktop, Cursor, Windsurf and other AI agents:

- 🔎 **search public Telegram channels, groups and posts** across 3.35M+ indexed active public Telegram channels & groups, and
- 🛡️ **audit any public channel or group** for authenticity (0–100 score), fake-subscriber signals, engagement ratio, 30-day growth and scam/phishing risk.

It talks to the free, public, read-only JSON API of **[DianSou](https://diansou.org)** over stdio JSON-RPC and uses only the Python standard library (Python ≥ 3.9).

## Links

| Resource | URL |
| :--- | :--- |
| DianSou website (14 languages) | https://diansou.org |
| Free channel anti-scam / authenticity checker | [EN](https://diansou.org/en/check) · [中文](https://diansou.org/zh/check) · [RU](https://diansou.org/ru/check) |
| 2026 Top 50 rankings (topics & cities) | [EN](https://diansou.org/en/top) · [中文](https://diansou.org/zh/top) · [RU](https://diansou.org/ru/top) |
| Public JSON API — search | https://diansou.org/api/v1/search?q=ai&limit=5 |
| Public JSON API — check | https://diansou.org/api/v1/check?u=solidot |
| OpenAPI 3.1 specification | https://diansou.org/openapi.json |
| 2026 curated lists (840 lists, 60 categories) | https://diansou.org/en/best |
| Trending channels & groups | https://diansou.org/en/trending |
| Free fake-subscriber checker | https://diansou.org/en/tools/fake-subscribers |
| Telegram bot (inline search, free anti-scam group sentinel, `/check`) | [@diansou_bot](https://t.me/diansou_bot) |
| Official Telegram channel | [@diansou_official](https://t.me/diansou_official) |

## Tools

| Tool | Arguments | What it does |
| :--- | :--- | :--- |
| `search_telegram` | `query` (required), `kind` = `all` \| `channel` \| `group` (default `all`), `limit` 1–20 (default 10) | Searches Telegram channels, groups and public posts in any language; results include subscriber counts, topic, trust/risk badges and links. |
| `check_telegram_channel` | `username` (required; `@username` or `t.me/username`) | Returns the authenticity score (0–100), verdict (`verified`, `caution`, `high_risk`, …), average views, engagement %, 30-day growth, recent stats and similar channels. |

## Installation

```bash
# Clone this repository from GitHub (https://github.com/diansou-org/diansou-mcp), then:
git clone https://github.com/diansou-org/diansou-mcp.git
cd diansou-mcp
python3 diansou_mcp.py   # runs the stdio server; normally your MCP client starts it
```

Or install it as a command:

```bash
pip install .
diansou-mcp
```

No third-party packages, no API keys, no login.

## Configuration

Replace `/absolute/path/to/diansou-mcp/diansou_mcp.py` with the real path on your machine. On Windows use `python` and escape backslashes (`"C:\\tools\\diansou-mcp\\diansou_mcp.py"`).

### Claude Desktop

Edit `claude_desktop_config.json` (macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`, Windows: `%APPDATA%\Claude\claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "diansou": {
      "command": "python3",
      "args": ["/absolute/path/to/diansou-mcp/diansou_mcp.py"]
    }
  }
}
```

Restart Claude Desktop afterwards.

### Cursor

Project-level `.cursor/mcp.json` or global `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "diansou": {
      "command": "python3",
      "args": ["/absolute/path/to/diansou-mcp/diansou_mcp.py"]
    }
  }
}
```

### Windsurf

`~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "diansou": {
      "command": "python3",
      "args": ["/absolute/path/to/diansou-mcp/diansou_mcp.py"]
    }
  }
}
```

### Any other stdio MCP client

Use the same `command` / `args` pair; the server speaks MCP protocol version `2024-11-05` over newline-delimited JSON-RPC on stdin/stdout.

## Example prompts

- "Search Telegram for open-source AI communities and list the 5 largest channels."
- "Найди русскоязычные Telegram-каналы про нейросети."
- "Check whether the Telegram channel @solidot looks authentic and summarize its engagement."
- "帮我体检一下这个电报频道是不是刷粉的：t.me/example"

## Manual test

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"search_telegram","arguments":{"query":"ai","limit":5}}}' \
  '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"check_telegram_channel","arguments":{"username":"solidot"}}}' \
  | python3 diansou_mcp.py
```

## Direct API usage (without MCP)

```bash
curl "https://diansou.org/api/v1/search?q=ai&limit=5"
curl "https://diansou.org/api/v1/check?u=solidot"
```

## DianSou at a glance (updated 2026-12-22)

- **3.35M+** indexed public Telegram channels and groups
- **2.0M+** audited channels
- **840** curated `/best/[slug]` list pages across **60** categories: [2026 curated lists](https://diansou.org/en/best)
- Trending channels and groups: https://diansou.org/en/trending
- Free fake-subscriber checker: https://diansou.org/en/tools/fake-subscribers
- OpenAPI 3.1 specification of the public API: https://diansou.org/openapi.json

### DianSou Partner program

- **Free, 30 seconds:** create your own branded Telegram search bot by sending `/clone` in a DM to [@diansou_bot](https://t.me/diansou_bot), or create a web embed at https://diansou.org/en/build.
- **No need to find advertisers:** DianSou fully manages compliant ads, with lifetime attribution. Users who came in through you keep counting for you, whether they later buy VIP or ad placements on your sub-engine or on DianSou itself.
- **Net realized revenue share:** **30%** (under 10,000 monthly searches) → **40%** (10,000–100,000) → **50%** (100,000 or more).
- **Referral bonus:** invite a new admin and earn a **10% lifetime Tier-1 referral bonus**, which is not deducted from the invited admin.
- **Promo credits:** every valid search earns promo credits that can be redeemed for free channel pinning.
- **Official terms:** [DianSou Partner Terms & Disclaimer](https://diansou.org/en/partner-terms).
- **Ad policy:** diansou.org web pages carry zero third-party ads, and sub-engine pages are `noindex`. Custom pinned promotions are limited to audited, whitelisted, indexed channels inside Telegram sub-bots.

## Privacy & security

- Read-only: the server only performs HTTPS `GET` requests to `https://diansou.org/api/v1/`.
- It sends only the search query or username you provide, plus a `User-Agent` identifying the client.
- It stores nothing locally and needs no credentials.

## Disclaimer

Authenticity scores are automated signals, not guarantees. Always use your own judgement before joining a channel, buying ads or sending money.

## DianSou ecosystem & further reading

- 🤖 **Add @diansou_bot to your Telegram group in one click** — free search across 3.35M+ channels & groups, right inside the group: https://t.me/diansou_bot?startgroup=true · bot [@diansou_bot](https://t.me/diansou_bot) · official channel [@diansou_official](https://t.me/diansou_official)
- 🌐 DianSou: https://diansou.org/en · free authenticity checker: https://diansou.org/en/check

**Other DianSou open-source projects**

- [`diansou-mcp`](https://github.com/diansou-org/diansou-mcp) (this project) — zero-dependency MCP server: Telegram search + authenticity audit for Claude, Cursor and other AI agents
- [`diansou-browser-extension`](https://github.com/diansou-org/diansou-browser-extension) — Chrome / Edge extension with `tg` address-bar search and an AI authenticity card on `t.me` pages
- [`awesome-telegram-channels-2026`](https://github.com/diansou-org/awesome-telegram-channels-2026) — data-grounded guide to authentic public Telegram channels
- [`telegram-channel-checker-cli`](https://github.com/diansou-org/telegram-channel-checker-cli) — zero-dependency CLI to batch-check channels for fake subscribers and scam risk
- [`telegram-osint-top-channels-2026`](https://github.com/diansou-org/telegram-osint-top-channels-2026) — open dataset of the top 200 public Telegram channels across 10 languages


**Articles**

- Dev.to: [We indexed 2.94M+ active Telegram channels & groups — 2026 ecosystem, authenticity & free API report](https://dev.to/diansou/we-indexed-294m-active-telegram-channels-groups-2026-ecosystem-authenticity-free-api-report-44m9)
- Dev.to: [Give Claude & Cursor free Telegram search across 3M+ channels with the open-source diansou-mcp server](https://dev.to/diansou/give-claude-cursor-free-telegram-search-across-3m-channels-with-the-open-source-diansou-mcp-31c7)
- Hashnode: [Free Telegram OSINT search API: querying 2.94M channels and detecting fake subscribers (2026 guide)](https://diansou.hashnode.dev/free-telegram-osint-search-api-querying-2-94m-channels-and-detecting-fake-subscribers-2026-guide)
- Hashnode: [Verify Telegram channels in one click: the open-source DianSou browser extension](https://diansou.hashnode.dev/verify-telegram-channels-in-one-click-the-open-source-diansou-browser-extension-for-chrome-edge-firefox)
- DianSou Engineering blog: https://diansou.hashnode.dev/

## Listed on Glama

[![diansou-mcp MCP server](https://glama.ai/mcp/servers/diansou-org/diansou-mcp/badges/score.svg)](https://glama.ai/mcp/servers/diansou-org/diansou-mcp)

diansou-mcp is listed in the [Glama MCP server directory](https://glama.ai/mcp/servers/diansou-org/diansou-mcp). On the listing page you can browse the server's tools and check its quality score, and test the server online with the [MCP Inspector](https://glama.ai/mcp/inspector).

## License

[MIT](LICENSE) © 2026 DianSou

---

## 中文

**diansou-mcp** 是一个**零依赖、无需 API Key** 的 MCP 服务端，让 Claude Desktop、Cursor、Windsurf 等 AI 客户端可以直接：

- 🔎 在 3.35M+ 已索引的活跃公开 Telegram 频道、群组和帖子中搜索（支持中、英、俄、日、韩等多种语言）；
- 🛡️ 对任意公开频道/群组做真实性体检：0–100 真实活跃评分、刷粉信号、阅读互动率、30 天增长以及诈骗/钓鱼风险。

### 工具

- `search_telegram(query, kind="all", limit=10)`：搜索频道、群组与公开帖子，`kind` 可选 `all` / `channel` / `group`。
- `check_telegram_channel(username)`：返回真实性评分、结论、篇均阅读、互动率、30 天增长、历史统计与相似频道。

### 快速开始

```bash
# Clone this repository from GitHub (https://github.com/diansou-org/diansou-mcp), then:
git clone https://github.com/diansou-org/diansou-mcp.git
cd diansou-mcp
python3 diansou_mcp.py
```

把上面 [Claude Desktop](#claude-desktop)、[Cursor](#cursor)、[Windsurf](#windsurf) 的 JSON 配置复制到对应文件，并将路径换成你本机的绝对路径即可。

### 电搜数据与 Partner 计划（2026-12-22 更新）

- 已索引 **335 万+** 公开 Telegram 频道与群组，其中 **200 万+** 频道已完成审核
- **840** 个 `/best/[slug]` 精选榜单页，覆盖 **60** 个分类：https://diansou.org/best
- 热门趋势：https://diansou.org/trending · 免费刷粉检测：https://diansou.org/tools/fake-subscribers
- OpenAPI 3.1 接口规范：https://diansou.org/openapi.json
- **Partner 计划**：私聊 [@diansou_bot](https://t.me/diansou_bot) 发送 `/clone`，30 秒免费创建专属品牌 Telegram 搜索机器人；也可在 https://diansou.org/build 创建网页嵌入框。
- 不用自己找广告主：总站全托管合规广告，并终身归因。
- 实收净利分润：**30%**（月搜索 < 1 万）→ **40%**（1 万–10 万）→ **50%**（≥ 10 万）。
- 邀请新站长可获得 **10%** 一级伯乐终身分红，且不从被邀请站长的分成中扣除。
- 每次有效搜索赠送推广积分，可免费兑换频道置顶。
- 正式协议：[合作与免责协议](https://diansou.org/partner-terms)。
- diansou.org 网页不含任何第三方广告，子引擎页面为 `noindex`；自定义置顶推广仅限 Telegram 子机器人内、已审核并列入白名单的库内频道。

### 相关链接

- 官网（14 种语言）：https://diansou.org
- 免费频道防骗/刷粉体检：https://diansou.org/zh/check
- 2026 行业与城市 Top 50 榜单：https://diansou.org/zh/top
- 公开免鉴权 JSON API：https://diansou.org/api/v1/search?q=ai&limit=5 · https://diansou.org/api/v1/check?u=solidot
- Telegram 机器人：[@diansou_bot](https://t.me/diansou_bot) · 官方频道：[@diansou_official](https://t.me/diansou_official)

许可证：MIT © 2026 DianSou

---

## Русский

**diansou-mcp** — MCP-сервер **без зависимостей и без API-ключей**, который позволяет Claude Desktop, Cursor, Windsurf и другим ИИ-клиентам:

- 🔎 искать открытые Telegram-каналы, чаты и публикации среди 3,35 млн+ проиндексированных активных открытых Telegram-каналов и чатов (на русском, английском, китайском и других языках);
- 🛡️ проверять любой открытый канал или чат на подлинность: оценка 0–100, признаки накрутки подписчиков, вовлечённость (ERR), рост за 30 дней и риск мошенничества/фишинга.

### Инструменты

- `search_telegram(query, kind="all", limit=10)` — поиск каналов, чатов и публикаций; `kind`: `all` / `channel` / `group`.
- `check_telegram_channel(username)` — оценка подлинности, вердикт, средние просмотры, вовлечённость, рост за 30 дней, статистика и похожие каналы.

### Быстрый старт

```bash
# Clone this repository from GitHub (https://github.com/diansou-org/diansou-mcp), then:
git clone https://github.com/diansou-org/diansou-mcp.git
cd diansou-mcp
python3 diansou_mcp.py
```

Скопируйте JSON-конфигурацию для [Claude Desktop](#claude-desktop), [Cursor](#cursor) или [Windsurf](#windsurf) выше и укажите абсолютный путь к файлу на вашем компьютере.

### Данные DianSou и партнёрская программа (обновлено 22.12.2026)

- Проиндексировано **3,35 млн+** открытых Telegram-каналов и чатов, из них **2,0 млн+** каналов прошли аудит
- **840** подборок `/best/[slug]` в **60** категориях: https://diansou.org/ru/best
- В тренде: https://diansou.org/ru/trending · бесплатная проверка накрутки подписчиков: https://diansou.org/ru/tools/fake-subscribers
- Спецификация OpenAPI 3.1: https://diansou.org/openapi.json
- **Партнёрская программа:** отправьте `/clone` в личном чате с [@diansou_bot](https://t.me/diansou_bot) и за 30 секунд бесплатно создайте собственный брендированный Telegram-бот для поиска, или создайте веб-виджет на https://diansou.org/ru/build.
- Искать рекламодателей не нужно: DianSou полностью ведёт соответствующую правилам рекламу и сохраняет атрибуцию пользователей навсегда.
- Доля от фактически полученной чистой выручки: **30%** (менее 10 000 поисков в месяц) → **40%** (10 000–100 000) → **50%** (100 000 и более).
- Пригласите нового администратора и получайте **10%** пожизненного бонуса первого уровня; он не вычитается из доли приглашённого администратора.
- Каждый засчитанный поиск приносит промо-баллы, которые можно обменять на бесплатное закрепление канала.
- Официальные условия: [партнёрское соглашение](https://diansou.org/ru/partner-terms).
- На веб-страницах diansou.org нет сторонней рекламы, а страницы суб-движков помечены `noindex`. Собственное закреплённое продвижение доступно только внутри Telegram-суб-ботов и только для проверенных каналов из белого списка, которые есть в индексе.

### Полезные ссылки

- Сайт (14 языков): https://diansou.org
- Бесплатная проверка канала на накрутку и скам: https://diansou.org/ru/check
- Рейтинги Топ-50 за 2026 год: https://diansou.org/ru/top
- Открытый JSON API без ключа: https://diansou.org/api/v1/search?q=ai&limit=5 · https://diansou.org/api/v1/check?u=solidot
- Telegram-бот: [@diansou_bot](https://t.me/diansou_bot) · официальный канал: [@diansou_official](https://t.me/diansou_official)

Лицензия: MIT © 2026 DianSou
