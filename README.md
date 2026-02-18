# X Trends Creative Product Analysis Skill

## Introduction

This is a Skill created for Claude Code to analyze X (Twitter) trending topics and generate creative merchandise design recommendations.

## Features

- **Auto-fetch X Trends** - Retrieve real-time trending data via the Apify X Trends Scraper API
- **Deep Background Research** - Use Web Search to gather social media, news context, and user insights
- **AI-Powered Scoring** - 100-point scoring system evaluating product potential across 4 dimensions
- **Creative Product Generation** - Automatically generate market category, product name, target audience, and detailed info
- **Visualized Dashboard** - Generate interactive HTML reports with tier-based display by score

## Scoring System (Total: 100 Points)

| Dimension | Points | Description |
|-----------|--------|-------------|
| Development Potential | 40 pts | Market size, technical feasibility, trend longevity, competitive landscape |
| Interest Level | 20 pts | Creative uniqueness, emotional appeal, viral potential |
| Practical Utility | 20 pts | Daily life integration, problem-solving capability, audience size |
| Production Ease | 20 pts | Manufacturing complexity, material accessibility, small-batch cost efficiency |

## How to Use

### 1. Ensure the Skill is Installed

Place this folder in one of the following locations:
- `~/.claude/skills/x-trends-analyzer/`
- `<project-root>/.claude/skills/x-trends-analyzer/`

### 2. Configure Your Apify API Token

**Required**: You need an Apify API token to fetch X trending topics.

1. Sign up at https://apify.com (free tier available)
2. Go to https://console.apify.com/settings/integrations to find your API token
3. Provide the token when the skill asks for it, or set it as an environment variable: `APIFY_TOKEN`

**Actor**: Apify X Trends Scraper (ID: `21oef9diXB9FMTRd9`)

**API Call Pattern**:
```bash
# Step 1: Run the actor
POST https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?token=YOUR_TOKEN&waitForFinish=120

# Step 2: Get dataset items
GET https://api.apify.com/v2/datasets/{datasetId}/items?token=YOUR_TOKEN
```

**Data Format** (typical Apify X Trends output):
```json
[
  {
    "rank": 1,
    "name": "#TrendingTopic",
    "tweetVolume": "125K",
    "url": "https://x.com/search?q=%23TrendingTopic",
    "location": "Worldwide",
    "scrapedAt": "2026-02-17T10:00:00.000Z"
  }
]
```

### 3. Invoke the Skill

In Claude Code, simply say:

```
Analyze X trending topics
```

Or more specifically:

```
Analyze today's X trending topics and generate a product ideas report
```

Or with a location:

```
Analyze X trending topics for the United States and find product opportunities
```

Claude will automatically recognize and use this Skill to fetch real-time trending data from Apify.

## Output

The Skill generates the following files:

1. **x-trends-analysis-{date}.html** - Interactive visualization dashboard
   - Tier-based display by score (Outstanding >=80, Good 60-79)
   - Detailed product information and score analysis
   - Sort, filter, and search functionality

2. **x-trends-data-{date}.json** (optional) - Structured data for further processing

## Dashboard Features

The generated HTML dashboard includes:

- **Header Stats** - Total analyzed, average score, top categories, trend location
- **Outstanding Products** (>=80) - Gold theme, recommended for priority development
- **Good Products** (60-79) - Blue theme, worth considering for development
- **Other Products** (<60) - Gray theme, monitor or needs refinement
- **Interactive Features** - Sort, filter, search
- **Score Details** - Visual progress bars for 4 dimensions
- **Background Research** - Social media, news, and user insight summaries

## Workflow

```
User says "Analyze X trends" → Provide Apify API token → Run Apify actor 21oef9diXB9FMTRd9
→ Fetch dataset items → Parse top 10-15 trending topics
→ 2 web searches per trend → AI analysis generates product ideas
→ Calculate scores → Generate HTML Dashboard
```

## Example Use Cases

### Case 1: Daily Trend Monitoring
```
Analyze today's X trending topics
```

### Case 2: Location-Specific Analysis
```
Analyze X trending topics in the United States, focusing on tech themes
```

### Case 3: Startup Product Selection
```
Analyze X trending topics to find low-cost startup product ideas
```

### Case 4: Creative/Cultural Products
```
Analyze X trending topics that could be turned into merchandise or fan products
```

## API Details

**Provider**: Apify
**Actor ID**: 21oef9diXB9FMTRd9
**Actor Page**: https://console.apify.com/actors/21oef9diXB9FMTRd9
**API Docs**: https://docs.apify.com/api/v2
**Update Frequency**: On-demand (run the actor when needed)
**Data Source**: X (Twitter) trending topics

**API Features**:
- Supports multiple locations (Worldwide, US, UK, and 60+ countries)
- Returns trending hashtags/keywords with tweet volume
- Supports run history and dataset storage on Apify platform
- Apify free tier available for low-frequency usage

**Notes**:
- Each actor run consumes Apify credits; monitor usage at https://console.apify.com
- Free tier provides limited monthly credits; upgrade for higher frequency usage
- API token is required for every run

## Advanced Features (Optional)

If you need more powerful functionality, ask Claude to add:

- **Trend Comparison** - Compare with historical data to identify rising/falling trends
- **Competitive Analysis** - Check Amazon/Etsy/Redbubble for similar products
- **Visual Charts** - Score distribution pie charts, heat trend graphs
- **Export Options** - CSV, PDF, and more formats

## Notes

- **API Credits** - Be aware of Apify credit consumption per run
- **Data Freshness** - Trending data changes fast; analyze promptly
- **Scoring Subjectivity** - Scores are AI-based judgments; human review is recommended
- **Market Research** - Conduct thorough market research before actual production

## Troubleshooting

### Issue 1: Skill not triggering automatically
- Confirm SKILL.md is in the correct path
- Explicitly mention "X trending" or "X trends" keywords in your request

### Issue 2: Apify API returns error
- Verify your API token is correct
- Check Apify account credit balance at https://console.apify.com
- Try running the actor manually from the Apify console to diagnose issues

### Issue 3: Dataset returns empty data
- Try running the actor again (temporary issues can occur)
- Check Apify actor status page for any outages
- Try using the mock data fallback for testing

### Issue 4: Web search results are irrelevant
- Claude will automatically optimize search keywords
- You can specify a search focus in your request

## Version Info

- **Version**: v2.0
- **Updated**: 2026-02-17
- **Previous Version**: v1.2 (Weibo Trends Analyzer)
- **Compatibility**: Claude Code (all versions)
- **License**: MIT License

## Contact

If you have questions or suggestions:
- Check the Claude Code official documentation
- Submit an Issue on GitHub

---

**Enjoy using this Skill to discover business opportunities in X trending topics!**
