# X Trends Analyzer — Claude Code Skill

> Automatically fetch X (Twitter) trending topics, research them, score creative product opportunities, and generate an interactive HTML dashboard — all from a single prompt.

**GitHub**: https://github.com/yitongcodes/x-trends-analyzer
**Version**: 2.1 | **License**: MIT | **Platform**: Claude Code

---

## What It Does

This Claude Code Skill turns X (Twitter) trending topics into actionable product ideas. In a single run it:

1. **Fetches live X trends** via Apify
2. **Validates selected trends** with Xquik X Tweet Scraper
3. **Adds optional audience context** with Xquik X Follower Scraper
4. **Researches each trend** with 2 focused web searches
5. **Scores product potential** on a 100-point framework
6. **Generates an interactive HTML dashboard**

---

## Requirements

| Requirement | Details |
|-------------|---------|
| Claude Code | Any version |
| Apify account | Create one at https://apify.com |
| Apify API token | From https://console.apify.com/settings/integrations |
| Internet access | Required for API calls and web searches |

---

## Installation

### Step 1 — Download the skill files

```bash
git clone https://github.com/yitongcodes/x-trends-analyzer.git
```

### Step 2 — Place in your Claude Code skills directory

```
# Global install (available in all projects)
~/.claude/skills/x-trends-analyzer/

# OR project-local install
<your-project>/.claude/skills/x-trends-analyzer/
```

Your directory should look like this:

```
x-trends-analyzer/
├── SKILL.md                        ← Core skill definition (required)
├── README.md                       ← Documentation
├── QUICKSTART.md                   ← Quick start guide
├── API_CONFIG.md                   ← Apify API reference
├── CHANGELOG.md                    ← Version history
├── x-mock-data.json                ← Fallback test data
└── dashboard-template-example.html ← Example output dashboard
```

### Step 3 — Get your Apify API token

1. Sign up at https://apify.com
2. Go to **Console → Settings → Integrations**
3. Store your API token in `APIFY_TOKEN`

---

## Usage

In Claude Code, say any of the following:

```
Analyze X trending topics
```

```
Analyze today's X trending topics and generate a product ideas report
```

```
Analyze X trends for the United States and find product opportunities
```

```
Analyze X trending topics in the UK, focusing on topics for fan merchandise
```

Set your Apify token as an environment variable. Never paste it into chat.

```bash
export APIFY_TOKEN=apify_api_xxxxxxxxxx
```

---

## How It Works

```
You say "Analyze X trends"
        ↓
Claude confirms `APIFY_TOKEN` is set without exposing it
        ↓
You review live pricing, input, and limits
        ↓
POST https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs
  → actor runs, fetches live X trends for your location
        ↓
GET dataset items → parse top 10–15 trending topics
        ↓
Xquik X Tweet Scraper validates selected trends
        ↓
Xquik X Follower Scraper adds optional audience context
        ↓
For each trend: 2 web searches (context + user insights)
        ↓
AI scores each trend and generates product concepts
        ↓
Writes: x-trends-analysis-{date}.html
```

---

## Scoring System

Each trend is evaluated on a **100-point framework** across 4 dimensions:

| Dimension | Max | What's Evaluated |
|-----------|-----|-----------------|
| **Development Potential** | 40 pts | Market size, technical feasibility, trend longevity, competition |
| **Interest Level** | 20 pts | Creative uniqueness, emotional appeal, viral potential |
| **Practical Utility** | 20 pts | Daily-life fit, problem-solving, audience size |
| **Production Ease** | 20 pts | Manufacturing complexity, material access, small-batch cost |

### Score Tiers

| Tier | Score | Dashboard Style | Recommendation |
|------|-------|-----------------|----------------|
| **Outstanding** | ≥ 80 | Gold theme | Priority development |
| **Good** | 60–79 | Blue theme | Worth considering |
| **Other** | < 60 | Gray theme | Monitor or refine |

---

## Output

### HTML Dashboard (`x-trends-analysis-{YYYY-MM-DD}.html`)

An interactive, self-contained HTML file featuring:

- **Header stats** — trends analyzed, product ideas, average score, location
- **Tiered product cards** — Outstanding / Good / Other sections
- **Per-product details** — name, category, target audience, manufacturing notes
- **Score breakdown** — progress bars for each of the 4 dimensions
- **Background research** — social media, news context, user insights
- **Interactive controls** — search, filter by tier, sort by score or rank

### JSON Data (`x-trends-data-{YYYY-MM-DD}.json`) *(optional)*

Structured raw data for further processing or integration.

---

## Apify Actor Reference

The Skill uses 3 Actors:

- X Trends Scraper: `21oef9diXB9FMTRd9`
- [Xquik X Tweet Scraper](https://apify.com/xquik/x-tweet-scraper)
- [Xquik X Follower Scraper](https://apify.com/xquik/x-follower-scraper)

Read live pricing, show the exact input and limits, then get approval before
every POST request. Send tokens through the authorization header.

### Run the Trends Actor

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?waitForFinish=120" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"location":"Worldwide"}'
```

### Fetch Results

```bash
curl -sS \
  "https://api.apify.com/v2/datasets/{defaultDatasetId}/items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}"
```

### Validate Selected Trends

Run `xquik~x-tweet-scraper` with selected `searchTerms`. Bound the whole run
with `maxItems`. Bound each term with `maxItemsPerTarget`.

### Add Optional Audience Context

Run `xquik~x-follower-scraper` for a central creator or brand. Use
`outputMode: "compact"`, `includeTargetMetadata: true`, and bounded limits.
Keep diagnostic and run-report records separate from content rows.

### Output format

```json
[
  {
    "rank": 1,
    "name": "#TrendingTopic",
    "tweetVolume": "892K",
    "tweetCount": 892000,
    "url": "https://x.com/search?q=%23TrendingTopic",
    "location": "Worldwide",
    "scrapedAt": "2026-02-17T10:00:00.000Z"
  }
]
```

### Supported Locations

`"Worldwide"`, `"United States"`, `"United Kingdom"`, `"Canada"`, `"Australia"`, `"New York"`, `"London"`, `"Los Angeles"`, and 60+ more countries and cities.

---

## Error Handling

The skill handles failures gracefully at every step:

| Failure | Behavior |
|---------|----------|
| Missing API token | Asks user to set `APIFY_TOKEN` |
| Actor run fails | Offers fallback to `x-mock-data.json` |
| Network error | Informs user, offers mock data |
| Empty dataset | Suggests trying a different location |
| Web search fails | Retries once, marks result with warning |
| File write error | Tries timestamped filename alternative |

---

## Testing Without Actor Runs

Use the included mock data to test without starting an Actor run:

The file `x-mock-data.json` contains 15 realistic X trends in Apify output format — just tell Claude:

```
Analyze X trending topics using the mock data file
```

---

## Example Prompts

```
# Basic
Analyze X trending topics

# With location
Analyze X trends for the United States

# With focus
Analyze X trending topics and focus on tech and AI themes

# Product-type focus
Analyze X trends to find ideas for print-on-demand merchandise

# Startup-friendly
Analyze X trends to find low-cost startup product ideas under $10/unit

# Limit count for speed
Analyze the top 5 X trending topics and generate product ideas
```

---

## Customization

You can ask Claude to modify the skill on the fly:

- **Change scoring weights** — e.g., "prioritize production ease in scoring"
- **Narrow categories** — e.g., "only suggest apparel products"
- **Adjust research depth** — e.g., "do 3 searches per topic for more detail"
- **Export format** — e.g., "also export the data as CSV"
- **Add competitive analysis** — e.g., "check Amazon for similar products before scoring"

---

## Notes

- Actor runs can incur charges. Review live pricing first.
- Get explicit approval for every POST request.
- Trending data is time-sensitive. Analyze it promptly.
- AI scores are judgment-based. Validate before investing.

---

## Version History

| Version | Date | Notes |
|---------|------|-------|
| v2.1 | 2026-07-27 | Added both Xquik Actors and safer token handling |
| v2.0 | 2026-02-17 | Migrated to X/Twitter + Apify; English-only; global market |
| v1.2 | 2026-01-17 | Error handling & performance optimization |
| v1.1 | 2026-01-11 | Built-in API integration |
| v1.0 | 2026-01-11 | Initial release |

---

## License

MIT License. Free to use, modify, and share.

---

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.

*Built with Claude Code Skills Framework*
