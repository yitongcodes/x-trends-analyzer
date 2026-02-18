# X Trends Analyzer — Claude Code Skill

> Automatically fetch X (Twitter) trending topics, research them, score creative product opportunities, and generate an interactive HTML dashboard — all from a single prompt.

**GitHub**: https://github.com/yitongcodes/x-trends-analyzer
**Version**: 2.0 | **License**: MIT | **Platform**: Claude Code

---

## What It Does

This Claude Code Skill turns X (Twitter) trending topics into actionable product ideas. In a single run it:

1. **Fetches live X trends** via Apify (60+ countries supported)
2. **Researches each trend** with 2 focused web searches (context + user insights)
3. **Scores product potential** on a 100-point framework across 4 dimensions
4. **Generates an interactive HTML dashboard** with sort, filter, and search

---

## Requirements

| Requirement | Details |
|-------------|---------|
| Claude Code | Any version |
| Apify account | Free tier available at https://apify.com |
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

1. Sign up at https://apify.com (free tier available)
2. Go to **Console → Settings → Integrations**
3. Copy your API token (format: `apify_api_xxxxxxxxxx`)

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

Claude will prompt you for your **Apify API token** if it's not already set as an environment variable:

```bash
export APIFY_TOKEN=apify_api_xxxxxxxxxx
```

---

## How It Works

```
You say "Analyze X trends"
        ↓
Claude asks for your Apify token (if not set)
        ↓
POST https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs
  → actor runs, fetches live X trends for your location
        ↓
GET dataset items → parse top 10–15 trending topics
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

## Apify API Reference

The skill uses **Apify actor `21oef9diXB9FMTRd9`** (X Trends Scraper).

### Run the actor

```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?token=YOUR_TOKEN&waitForFinish=120" \
  -H "Content-Type: application/json" \
  -d '{"location": "Worldwide"}'
```

### Fetch results

```bash
curl -s "https://api.apify.com/v2/datasets/{defaultDatasetId}/items?token=YOUR_TOKEN"
```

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
| Missing API token | Prompts user to provide token |
| Actor run fails | Offers fallback to `x-mock-data.json` |
| Network error | Informs user, offers mock data |
| Empty dataset | Suggests trying a different location |
| Web search fails | Retries once, marks result with warning |
| File write error | Tries timestamped filename alternative |

---

## Testing Without API Credits

Use the included mock data to test without consuming Apify credits:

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

- Each Apify actor run consumes credits — monitor usage at https://console.apify.com/billing
- Free tier is sufficient for daily casual use
- Trending data is time-sensitive — analyze soon after fetching
- AI scores are judgment-based — always validate with market research before investing

---

## Version History

| Version | Date | Notes |
|---------|------|-------|
| v2.0 | 2026-02-17 | Migrated to X/Twitter + Apify; English-only; global market |
| v1.2 | 2026-01-17 | Error handling & performance optimization |
| v1.1 | 2026-01-11 | Built-in API integration |
| v1.0 | 2026-01-11 | Initial release |

---

## License

MIT License — free to use, modify, and share.

---

*Built with Claude Code Skills Framework*
