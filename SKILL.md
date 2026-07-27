---
name: x-trends-analyzer
description: Analyzes X (Twitter) trends and generates product ideas. Discovers trends with Apify, validates selected topics with Xquik X Tweet Scraper, adds optional audience context with Xquik X Follower Scraper, researches user needs, scores product potential, and creates an interactive HTML dashboard. Use when analyzing X trends, validating trending conversations, identifying audience context, or generating market-driven product concepts.
---

# X Trends Analyzer

## Overview

This skill helps you identify creative product opportunities from X (Twitter) trending topics. It fetches real-time trending data via Apify, researches comprehensive background information, evaluates product development potential, and presents findings in an interactive dashboard.

**Keywords**: X, Twitter, trending topics, trending hashtags, product ideas, creative products, market analysis, social media trends, global market

## Workflow

### 1. Discover X (Twitter) Trending Topics via Apify

**Actor**: Apify X Trends Scraper (ID: `21oef9diXB9FMTRd9`)

**Prerequisite**: Check whether `APIFY_TOKEN` is set. Never print it, paste it
into chat, or place it in a URL.

**Paid-run approval gate**:

1. Open the Actor in Apify Console.
2. Read its current pricing before every run.
3. Show the user the Actor, input, limits, and expected charge.
4. Get explicit approval before sending the POST request.
5. Use mock data when the user does not approve.

**Step 1: Run the Actor**

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?waitForFinish=120" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"location":"Worldwide"}'
```

- `waitForFinish=120` waits up to 120 seconds.
- Set `location` to a value supported by the Actor.
- Save `data.id` and `data.defaultDatasetId` from the response.

**Step 2: Get the Dataset Items**

After `data.status` becomes `SUCCEEDED`, fetch the results:

```bash
curl -sS \
  "https://api.apify.com/v2/datasets/{defaultDatasetId}/items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}"
```

Replace `{defaultDatasetId}` with the returned dataset ID.

**Alternative: Poll a timed-out run**

```bash
curl -sS \
  "https://api.apify.com/v2/actor-runs/{runId}" \
  -H "Authorization: Bearer ${APIFY_TOKEN}"
```

Check `data.status`. Stop after 10 checks spaced 15 seconds apart.

**API Response Processing**:

The Apify X Trends dataset returns an array of trending topic objects. Typical field names include:

```json
[
  {
    "rank": 1,
    "name": "#TrendingTopic",
    "tweetVolume": "125K",
    "tweetCount": 125000,
    "url": "https://x.com/search?q=%23TrendingTopic",
    "location": "Worldwide",
    "scrapedAt": "2026-02-17T10:00:00.000Z"
  }
]
```

**Field Mapping**:
- `rank` → Trending rank (or infer from array index + 1 if absent)
- `name` → Trending keyword or hashtag
- `tweetVolume` → Formatted volume (e.g., "125K Tweets") or raw count
- `tweetCount` → Numeric heat value (use `tweetVolume` if this is absent)
- `url` → Link to X search for this trend
- `location` → Geographic scope of the trend
- `scrapedAt` → Timestamp of data collection

**Note**: Exact field names may vary between actor versions. Adapt parsing based on the actual API response. If the response structure differs, inspect the first item and map fields accordingly.

**Parsing Instructions**:
1. Parse the JSON array from the dataset items response
2. For each item:
   - Rank = `rank` field or array index + 1
   - Keyword = `name` field
   - Heat/Volume = `tweetVolume` or `tweetCount` or equivalent
   - URL = `url` field if available
3. Limit analysis to top 10-15 items to manage processing time

**Error Handling**:

If the Apify API call fails, follow this fallback strategy:

1. **Missing API Token**:
   - Say: "Apify API token required. Set `APIFY_TOKEN` first."
   - Link to https://console.apify.com/settings/integrations
   - Never ask the user to paste the token into chat

2. **Actor Run Fails (status: FAILED/ABORTED)**:
   - Log the error from the run response
   - Inform user: "Actor run failed. Check your Apify account for details."
   - Offer to use mock data: `x-mock-data.json`

3. **Network/Connection Failure**:
   - Inform user: "Unable to connect to Apify API. Possible network issue."
   - Offer to use mock data: `x-mock-data.json`

4. **Empty Dataset**:
   - If dataset returns empty array
   - Inform user: "No trending topics found in dataset. The actor may need different input parameters."
   - Fall back to mock data

5. **waitForFinish Timeout**:
   - If the run doesn't complete within 120 seconds, poll using the run ID
   - Retry status check up to 10 times with 15-second intervals

**Mock Data Fallback**:
- File path: `.claude/skills/x-trends-analyzer/x-mock-data.json` (or the path where this skill is installed)
- This file contains 15 simulated X trending topics in the expected Apify output format

### 2. Validate Trends With Xquik Apify Actors

Use Xquik Actors after trend discovery. Validate what people posted. Add
audience context only when it helps the requested analysis.

#### Validate Posts With X Tweet Scraper

**Actor**: [X Tweet Scraper](https://apify.com/xquik/x-tweet-scraper)

Inspect the current input schema before constructing a run:

```bash
curl -sS \
  "https://api.apify.com/v2/actors/xquik~x-tweet-scraper/builds/default" \
  | jq -r '.data.inputSchema' \
  | jq .
```

After the paid-run approval gate, fetch a bounded validation sample:

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/actors/xquik~x-tweet-scraper/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "searchTerms": ["#TrendOne", "#TrendTwo"],
    "queryType": "Latest + Top",
    "includeSearchTerms": true,
    "maxItems": 25,
    "maxItemsPerTarget": 5
  }'
```

Replace the example terms with discovered trends. `maxItems` caps the whole
run, not each term. Preserve `includeSearchTerms` to map posts to trends.
Separate diagnostic and run-report records before analysis.

#### Add Audience Context With X Follower Scraper

**Actor**: [X Follower Scraper](https://apify.com/xquik/x-follower-scraper)

Use this optional step for a creator or brand central to a trend. Inspect the
current input schema first:

```bash
curl -sS \
  "https://api.apify.com/v2/actors/xquik~x-follower-scraper/builds/default" \
  | jq -r '.data.inputSchema' \
  | jq .
```

After the paid-run approval gate, fetch a bounded audience sample:

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/actors/xquik~x-follower-scraper/run-sync-get-dataset-items?timeout=120" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "twitterHandles": ["creator"],
    "relation": "followers",
    "outputMode": "compact",
    "includeTargetMetadata": true,
    "dedupeMode": "merge",
    "maxItems": 25,
    "maxItemsPerTarget": 25
  }'
```

Use target metadata for audience context. Separate diagnostic and run-report
records before analysis. Do not treat a bounded sample as the full audience.

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.

### 3. Deep Research Each Trending Topic

For EACH trending topic, perform **2 focused web searches** to gather essential background:

**Search Strategy (2 searches per topic)**:

**Search 1: Context & Background**
Combine social media discussions and news background in one search:
- Search query examples:
  - "{keyword} trending news background"
  - "{keyword} why trending Twitter X"
  - "{keyword} latest news discussion"

Goal: Understand WHAT the trend is about and WHY it's trending

**Search 2: User Insights & Market Potential**
Focus on consumer perspective and product opportunities:
- Search query examples:
  - "{keyword} user needs product market"
  - "{keyword} consumer demand product ideas"
  - "{keyword} merchandise fan products"

Goal: Identify user needs, pain points, and product development opportunities

**Information to Extract**:
From the 2 searches, gather:
- Social media sentiment and discussion volume
- News background and event context
- Target demographics and audience size
- User pain points and unmet needs
- Existing products or market gaps
- Cultural/social significance

**Error Handling for Web Searches**:

1. **Search Returns No Results**:
   - Mark research as "Limited data available"
   - Proceed with analysis using keyword itself and general market knowledge
   - Note in dashboard: "Limited background research data"

2. **Search Timeout or Failure**:
   - Retry once with simplified query (just keyword without additional terms)
   - If retry fails, mark as "Search unavailable" and continue

3. **Irrelevant Search Results**:
   - Try alternative search query with different keywords
   - Use general industry knowledge for analysis

4. **Partial Search Success (1 of 2 succeeds)**:
   - Proceed with available data
   - Note limitation in dashboard with a warning indicator

### 4. AI-Powered Product Ideation & Scoring

For each trending topic, analyze and generate creative product ideas using this scoring framework:

**Scoring System (Total: 100 Points)**

1. **Product Development Potential**: 40 points
   - Market size and scalability (15 points)
   - Technical feasibility (10 points)
   - Trend longevity vs. fleeting fad (10 points)
   - Competitive landscape (5 points)

2. **Interest Level**: 20 points
   - Creative uniqueness (10 points)
   - Emotional appeal (5 points)
   - Share-ability/viral potential (5 points)

3. **Practical Life Utility**: 20 points
   - Daily life integration (10 points)
   - Problem-solving capability (5 points)
   - Target audience size (5 points)

4. **Small-Scale Production Ease**: 20 points
   - Manufacturing complexity (10 points)
   - Material accessibility (5 points)
   - Cost efficiency for small batches (5 points)

**Product Concept Requirements**:

For each trend, generate 1-3 creative product concepts including:

- **Market Category**: Which product category (e.g., home decor, fashion accessories, stationery, tech gadgets, lifestyle products, toys, apparel, etc.)
- **Product Name**: Catchy, memorable name
- **Target Audience**: Specific demographic (age, interests, income level, lifestyle)
- **Manufacturing Characteristics**:
  - Production method (e.g., 3D printing, injection molding, screen printing, laser cutting, embroidery)
  - Material requirements
  - Minimum order quantity (MOQ) feasibility
  - Lead time estimates
  - Cost structure (per unit at different volumes)
- **Detailed Description**: How the product relates to the trending topic
- **Total Score**: Sum of all four scoring dimensions
- **Score Breakdown**: Brief justification for each score component

**Scoring Guidelines**:
- Be objective and realistic
- Consider global market context
- Factor in current manufacturing capabilities
- Account for trend cycle timing
- Evaluate both short-term trend exploitation and long-term product viability

### 5. Generate Interactive HTML Dashboard

Create a comprehensive, visually appealing HTML dashboard with the following structure:

**Dashboard Components**:

**A. Header Section**
```html
- Title: "X Trends Creative Product Analysis Report"
- Generation timestamp
- Trend location (e.g., "Worldwide" or "United States")
- Total trends analyzed count
- Summary statistics (average score, top categories, etc.)
```

**B. Highlight Section - Top Performers**
Display products by score tiers:

- **Outstanding - Score >= 80**:
  - Prominent display with gold/premium styling
  - Enlarged cards with detailed breakdown
  - Recommended action: "Priority development recommended"

- **Good - Score 60-79**:
  - Standard card layout with highlighted borders
  - Recommended action: "Worth considering for development"

- **Other Products - Score < 60**:
  - Compact list view
  - Recommended action: "Monitor or needs refinement"

**C. Product Cards**

Each product card should display:
```html
<div class="product-card score-tier-{excellent/good/other}">
  <div class="trend-info">
    <h3>{Trending Keyword/Hashtag}</h3>
    <span class="rank">Trending Rank: #{rank}</span>
    <span class="heat">Volume: {tweet_volume}</span>
    <span class="location">Location: {location}</span>
  </div>

  <div class="product-concept">
    <h4>{Product Name}</h4>
    <div class="total-score">{Total Score}/100</div>
    <div class="score-badge">{Outstanding/Good/Other}</div>

    <div class="details">
      <p><strong>Market Category:</strong> {market_category}</p>
      <p><strong>Target Audience:</strong> {target_audience}</p>
      <p><strong>Product Description:</strong> {description}</p>
      <p><strong>Manufacturing Details:</strong> {manufacturing_details}</p>
    </div>

    <div class="score-breakdown">
      <h5>Score Details</h5>
      <div class="score-bar">
        <span>Development Potential</span>
        <progress value="{score}" max="40"></progress>
        <span>{score}/40</span>
      </div>
      <div class="score-bar">
        <span>Interest Level</span>
        <progress value="{score}" max="20"></progress>
        <span>{score}/20</span>
      </div>
      <div class="score-bar">
        <span>Practical Utility</span>
        <progress value="{score}" max="20"></progress>
        <span>{score}/20</span>
      </div>
      <div class="score-bar">
        <span>Production Ease</span>
        <progress value="{score}" max="20"></progress>
        <span>{score}/20</span>
      </div>
    </div>

    <div class="analysis">
      <h5>Score Analysis</h5>
      <p>{score_justification}</p>
    </div>
  </div>

  <div class="research-summary">
    <h5>Background Research</h5>
    <ul>
      <li><strong>Social Media:</strong> {social_media_insights}</li>
      <li><strong>News Background:</strong> {news_background}</li>
      <li><strong>User Insights:</strong> {user_insights}</li>
    </ul>
  </div>
</div>
```

**D. Dashboard Styling Requirements**

```css
/* Color Scheme */
- Outstanding products (>=80): Gold/amber theme (#FFD700, #FFA500)
- Good products (60-79): Blue/cyan theme (#4A90E2, #50C8E8)
- Other products (<60): Gray/neutral theme (#95A5A6, #BDC3C7)

/* Design Guidelines */
- Responsive layout (grid or flexbox)
- Clean, modern aesthetics
- Clear visual hierarchy
- Easy-to-read typography (English)
- Interactive hover effects
- Sortable/filterable options
- Progress bars for score visualization
- Badge system for quick identification
```

**E. Interactive Features**

Include JavaScript for:
- Sort by score (highest to lowest, lowest to highest)
- Filter by score tier (Outstanding/Good/Other)
- Filter by market category
- Search functionality for keywords
- Expandable/collapsible detailed sections

**F. Footer Section**
```html
- Disclaimer about trend volatility
- Recommendation to conduct further market research
- Generation metadata (API source: Apify, analysis timestamp, location scope)
- Skill version information
```

### 6. File Output

Generate the following files:

1. **`x-trends-analysis-{YYYY-MM-DD}.html`**: Complete interactive dashboard
2. **`x-trends-data-{YYYY-MM-DD}.json`**: Raw structured data for further processing (optional)

**Error Handling for File Generation**:

1. **File Write Permission Denied**:
   - Try alternative filename with timestamp: `x-trends-analysis-{YYYY-MM-DD-HHmmss}.html`
   - If still fails, inform user: "Unable to write files. Please check directory permissions."

2. **HTML Generation Error**:
   - If template rendering fails, create simplified HTML version with basic table layout
   - Ensure at minimum: product names, scores, and basic descriptions are included

3. **Data Validation Before Output**:
   - Verify at least 1 product concept was generated
   - Check all scores are within valid ranges (0-40, 0-20, etc.)
   - Ensure required fields are present (product name, score, description)

4. **Large File Handling**:
   - If analyzing >20 topics, warn user about large file size
   - Consider generating paginated HTML or summary + detailed sections

## Best Practices

**Research Quality**:
- Perform 2 focused web searches per trending topic
- Synthesize information from multiple sources within each search
- Verify factual accuracy
- Note information freshness
- Prioritize quality over quantity in search results

**Product Ideation**:
- Think beyond obvious connections
- Consider global consumer behavior and cultural context
- Evaluate both short-term trend exploitation and long-term product viability
- Be creative but realistic
- Reference platforms like Amazon, Etsy, Product Hunt for market gap analysis

**Scoring Objectivity**:
- Use consistent criteria across all products
- Justify scores with specific evidence
- Avoid bias toward certain product categories
- Consider manufacturing realities in the context of print-on-demand, dropshipping, and small-batch production

**Dashboard Quality**:
- Ensure HTML renders correctly with proper UTF-8 encoding
- Test responsiveness on different screen sizes
- Validate HTML/CSS/JS syntax
- Make data visualizations clear and intuitive

## Example Usage Flow

```
User: "Analyze X trending topics"
or
User: "Analyze today's X/Twitter trending topics and generate product ideas"
or
User: "Analyze X trends for the United States and find product opportunities"

Claude:
1. Checks whether `APIFY_TOKEN` is set without exposing it
2. Shows the Trends Actor input, limits, and current pricing
3. Gets explicit approval before starting the run
4. Runs actor 21oef9diXB9FMTRd9 for the requested location
5. Fetches and parses the top 10-15 trending topics
6. Offers a bounded X Tweet Scraper validation sample
7. Offers X Follower Scraper context when a key account matters
8. For each topic:
   - Performs 2 focused web searches for background research
   - Handles search failures gracefully
   - Analyzes market potential and user needs
   - Generates creative product concepts
   - Calculates detailed scores
9. Validates all generated data
10. Generates the interactive HTML dashboard
11. Saves output files

Output:
- x-trends-analysis-2026-02-17.html
- x-trends-data-2026-02-17.json (optional)
```

## Limitations and Considerations

**API Dependencies**:
- Requires valid Apify API token
- Actor runs can incur charges; read live pricing and get approval first
- Actor may have rate limits; avoid running too frequently
- X Tweet Scraper and X Follower Scraper samples are deliberately bounded

**Web Search Constraints**:
- Search results quality depends on keyword specificity
- Trend analysis requires current, up-to-date information

**Scoring Subjectivity**:
- Despite structured framework, some scoring involves judgment
- Market conditions change rapidly
- Manufacturing feasibility requires domain expertise validation

**Dashboard Limitations**:
- Static HTML file (not a live web application)
- Requires modern browser for best experience
- Large datasets (>50 products) may impact page performance

## Technical Requirements

**Tools Available**:
- Bash: For Apify API calls using curl
- WebSearch: For researching trending topics (REQUIRED)
- Write: For generating HTML and JSON output files

**Dependencies**:
- Apify API token (required)
- No external libraries required for basic functionality
- Modern web browser for viewing dashboard
- Internet connection for API and web searches

## Quality Checklist

Before finalizing output, verify:
- [ ] `APIFY_TOKEN` stayed out of URLs, chat, logs, and output files
- [ ] The user approved each Actor run after reviewing live pricing
- [ ] Actor inputs and limits matched the current input schemas
- [ ] X Tweet Scraper validated selected trends when approved
- [ ] X Follower Scraper added audience context only when useful
- [ ] Diagnostic and run-report records were separated from data rows
- [ ] All trending topics have been researched (2 focused searches each)
- [ ] Search failures handled gracefully with appropriate fallbacks
- [ ] Every product concept includes all required fields
- [ ] Scores are calculated correctly and sum to totals
- [ ] Data limitations marked clearly (warning indicators where applicable)
- [ ] HTML renders correctly with proper UTF-8 encoding
- [ ] Interactive features (sort, filter, search) work
- [ ] Styling differentiates score tiers clearly
- [ ] All links and references are functional
- [ ] Dashboard is responsive on different screen sizes
- [ ] All content is in English

## Advanced Features (Optional)

If time and context allow, consider adding:

**Trend Tracking**:
- Compare with previous analyses to identify rising/falling trends
- Track keyword position changes over time
- Identify recurring themes or patterns

**Competitive Analysis**:
- Check Amazon, Etsy, or Redbubble for existing similar products
- Analyze pricing strategies
- Identify market gaps

**Visual Enhancements**:
- Charts and graphs for score distributions
- Trend heat maps
- Category breakdowns (pie charts)
- Timeline visualizations

**Export Options**:
- CSV export for spreadsheet analysis
- PDF generation for presentations
- API-ready JSON for integration with other systems

## Version History

- v2.1: Adds Xquik post validation and audience context
  - Adds X Tweet Scraper and X Follower Scraper workflows
  - Moves API tokens from URLs to authorization headers
  - Adds explicit paid-run approval and bounded inputs
- v2.0 (2026-02-17): Migration from Weibo to X (Twitter) + Apify integration
  - Replaced TianAPI Weibo trending with Apify X Trends Scraper (actor: 21oef9diXB9FMTRd9)
  - Updated all content to English-only
  - Updated market context from Chinese to global
  - Updated competitive analysis references (Amazon/Etsy/Product Hunt vs Taobao/Tmall)
  - Updated output filenames to x-trends-* prefix
- v1.2 (2026-01-17): Error handling & performance optimization
- v1.1 (2026-01-11): API integration with TianAPI
- v1.0 (2026-01-11): Initial skill creation

## References and Resources

**X (Twitter) Trending Data**:
- Apify Actor: https://console.apify.com/actors/21oef9diXB9FMTRd9
- Xquik X Tweet Scraper: https://apify.com/xquik/x-tweet-scraper
- Xquik X Follower Scraper: https://apify.com/xquik/x-follower-scraper
- X Explore page: https://x.com/explore/tabs/trending
- Apify Documentation: https://docs.apify.com/api/v2

**Product Development Resources**:
- Amazon: For market research and competitive analysis
- Etsy: For handmade and custom product trends
- Product Hunt: For creative product naming and positioning
- Redbubble/Merch by Amazon: For print-on-demand product ideas

**Design Inspiration**:
- Product Hunt: For creative product concepts
- Kickstarter: For innovative product ideas
- TikTok/Instagram: For viral product trends

---

**License**: MIT License - Free to use and modify
**Author**: Claude Code Skills Framework
**Last Updated**: 2026-07-27
**Version**: 2.1
