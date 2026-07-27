# Quick Start Guide

## Get Started in 5 Minutes

### Step 1: Confirm the Skill is Installed

Check that your project directory structure looks like this:

```
Your Project/
└── .claude/
    └── skills/
        └── x-trends-analyzer/
            ├── SKILL.md                          # Core skill file
            ├── README.md                         # Documentation
            ├── dashboard-template-example.html   # Example template
            ├── x-mock-data.json                  # Test/fallback data
            └── QUICKSTART.md                     # This file
```

If so, the Skill is correctly installed!

### Step 2: Get Your Apify API Token

**Required**: You need an Apify API token to collect X (Twitter) trending topics.

1. Sign up at https://apify.com
2. Navigate to https://console.apify.com/settings/integrations
3. Copy your API token

Set the token as an environment variable. Never paste it into chat.

```bash
export APIFY_TOKEN=your_token_here
```

The Skill uses these Actors:

- X Trends Scraper: `21oef9diXB9FMTRd9`
- [Xquik X Tweet Scraper](https://apify.com/xquik/x-tweet-scraper)
- [Xquik X Follower Scraper](https://apify.com/xquik/x-follower-scraper)

### Step 3: Invoke the Skill

In Claude Code, simply say:

```
Analyze X trending topics
```

Or a more detailed request:

```
Analyze today's X trending topics and generate a product ideas report
```

Or specify a location:

```
Analyze X trending topics for the United States
```

### Step 4: Approve Each Actor Run

Claude will show the Actor, input, limits, and current pricing. Review them.
Give explicit approval before each POST request.

### Step 5: Wait for Analysis to Complete

Claude will automatically:
1. Run the approved Trends Actor
2. Parse the trending data
3. Offer bounded X Tweet Scraper validation
4. Offer X Follower Scraper context when useful
5. Perform 2 web searches per trending topic
6. Analyze and generate product ideas
7. Calculate scores using the 100-point system
8. Generate a visual HTML report

### Step 6: View the Results

After analysis is complete, a file will be generated:
- `x-trends-analysis-2026-02-17.html` - Open in a browser to view

---

## Common Usage Examples

### Example 1: Basic Analysis
```
Analyze X trending topics
```

### Example 2: Limit Count
```
Analyze the top 10 X trending topics and generate a product ideas report
```

### Example 3: Specify Location
```
Analyze X trending topics for the United Kingdom
```

### Example 4: Specify Focus
```
Analyze X trending topics, focusing on topics that can become fan merchandise
```

### Example 5: Startup Product Selection
```
Analyze X trending topics to find low-cost startup product ideas
```

### Example 6: Specific Domain
```
Analyze tech and lifestyle topics from X trending
```

---

## Understanding the Scoring System

### Total Score = 100 Points

| Dimension | Points | Key Considerations |
|-----------|--------|--------------------|
| **Development Potential** | 40 pts | Is the market big? Will it last? Is it technically feasible? |
| **Interest Level** | 20 pts | Is it innovative? Attractive? Will it spread? |
| **Practical Utility** | 20 pts | Is it useful? Does it solve problems? Is the audience large? |
| **Production Ease** | 20 pts | Easy to make? Are materials accessible? Is the cost reasonable? |

### Rating Tiers

- **Outstanding (>=80)**: Strongly recommended for development, high market potential
- **Good (60-79)**: Worth considering for development, needs further evaluation
- **Other (<60)**: Monitor or needs refinement

---

## Dashboard Feature Guide

The generated HTML report includes:

### Interactive Features
- **Search**: Enter keywords to quickly find relevant products
- **Filter**: Filter by tier (Outstanding/Good/Other)
- **Sort**: Sort by score or trending rank
- **Reset**: Clear all filters with one click

### Information Display
- **Header Stats**: Overall data overview, location, and timestamp
- **Product Cards**: Detailed info for each product
- **Visual Scores**: Progress bars for each scoring dimension
- **Background Research**: Social media, news, and user insights

---

## Important Notes

### Apify API
- Actor runs can incur charges
- Review live pricing before each run
- Approve the exact input and limits before each POST request
- Bound Xquik samples with `maxItems` and `maxItemsPerTarget`

### Data Quality
- Trending data is time-sensitive; analyze promptly
- Web search results affect the quality of product ideas
- Scores include AI judgment components; human review is recommended

### Practical Application
- Product ideas are for reference only; actual development requires market research
- Be mindful of intellectual property and trademark issues for fan/merchandise products
- Verify manufacturing qualifications and compliance

---

## Troubleshooting

### Issue: Skill not triggering

**Solutions**:
1. Confirm SKILL.md is in the correct path
2. Explicitly mention "X trending" or "X trends" in your request
3. Restart Claude Code

### Issue: Apify API returns an error

**Solutions**:
1. Verify your API token at https://console.apify.com/settings/integrations
2. Check your credit balance at https://console.apify.com
3. Run the actor manually from the Apify console to debug

### Issue: Empty or no trending data

**Solutions**:
1. Try running the actor again (may be a temporary issue)
2. Try a different location parameter (e.g., "United States" instead of "Worldwide")
3. Use mock data for testing: `x-mock-data.json`

### Issue: Search results are irrelevant

**Solutions**:
1. Specify the search focus in your request
2. Limit the number of trending topics to analyze
3. Manually provide additional background information

---

## Next Steps

### Read Full Documentation
- Read `README.md` for detailed features
- Check `SKILL.md` for technical details
- Open `dashboard-template-example.html` to view a sample report

### Explore Advanced Features
- Try comparing data across multiple days
- Customize scoring weights
- Add competitive analysis
- Export to PDF

### Customize the Skill
- Modify scoring criteria
- Adjust product categories
- Add analysis dimensions
- Optimize dashboard styling

---

## Get Help

Having issues?

1. Check the Claude Code Official Docs
2. Ask Claude directly in the conversation
3. Search for similar Skill examples
4. Submit an Issue on GitHub

---

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.

**Happy exploring. Discover business opportunities in X trending topics!**
