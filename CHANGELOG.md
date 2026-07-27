# Changelog - X Trends Analyzer Skill

## v2.1 - 2026-07-27 - Xquik Actor Enrichment and Safer Authentication

### Added

- Added Xquik X Tweet Scraper for bounded trend validation
- Added Xquik X Follower Scraper for optional audience context
- Added current-schema checks before Xquik Actor runs
- Added explicit approval before paid Actor runs
- Added regression checks for Actor identifiers and safe examples

### Improved

- Moved Apify tokens from URLs to authorization headers
- Removed instructions that exposed tokens through chat
- Replaced volatile plan and credit claims with live-pricing checks
- Documented whole-run and per-target limits
- Separated diagnostic records from content analysis
- Fixed invalid characters and inline styles in the dashboard example

---

## v2.0 - 2026-02-17 - Migration to X (Twitter) + Apify Integration

### Major Changes

**Platform Migration: Weibo -> X (Twitter)**
- Replaced TianAPI Weibo trending with Apify X Trends Scraper (actor ID: 21oef9diXB9FMTRd9)
- Data source changed from Chinese social media (Weibo) to global social media (X/Twitter)
- Market context updated from Chinese-specific to global consumer market
- Competitive analysis references updated: Amazon/Etsy/Product Hunt (vs. Taobao/Tmall/JD)

**API Integration: TianAPI -> Apify**
- New API: Apify X Trends Scraper
- Authentication changed: Built-in key -> User-provided Apify API token
- Run workflow: POST to run actor, wait for completion, GET dataset items
- Supports `waitForFinish` parameter for synchronous operation
- Location parameter added: support for 60+ countries and major cities
- Error handling updated for Apify-specific responses (run status polling, credit errors)

**Language: All English**
- All documentation, dashboard output, and data files updated to English-only
- Removed all Chinese language content
- HTML dashboard `lang` attribute updated to `en`
- Font stack simplified (removed Chinese font fallbacks)
- Output file names changed: `weibo-trends-*` -> `x-trends-*`

**Skill Name and Metadata**
- Skill name: `weibo-trends-analyzer` -> `x-trends-analyzer`
- Skill description updated for X/Twitter context
- Keywords updated to reflect X platform and global scope

**Mock Data**
- `weibo-mock-data.json` replaced by `x-mock-data.json`
- New format matches Apify X Trends Scraper output structure
- Fields: rank, name, tweetVolume, tweetCount, url, location, scrapedAt

**Dashboard**
- Title: "Weibo Trends Creative Product Analysis Report" -> "X Trends Creative Product Analysis Report"
- Added location display (e.g., "Worldwide", "United States")
- Removed Chinese font requirements
- Trend volume label: "Heat" -> "Volume"
- Added trend URL linking support

### Backward Compatibility

- Scoring system (100 points, 4 dimensions) unchanged
- Score tier thresholds (Outstanding >=80, Good 60-79, Other <60) unchanged
- HTML dashboard structure and interactive features unchanged
- 2-search-per-topic research strategy unchanged
- Error handling and fallback strategies maintained

---

## v1.2 - 2026-01-17 - Error Handling & Performance Optimization

### Enhanced Error Handling

**API Error Handling**
- Graceful degradation when API returns error codes
- Fallback strategy for network connection failures
- Invalid JSON response handling
- Empty data or malformed response handling
- Automatic mock data fallback

**Web Search Error Handling**
- Fallback when search returns no results
- Search timeout retry mechanism
- Smart handling of irrelevant results
- Data limitation markers for partial search success (warning indicators)

**File Generation Error Handling**
- File write permission checks
- Simplified fallback HTML on generation failure
- Data validation (score ranges, required fields)
- Large file handling optimization

### Performance Improvements

**Search Efficiency**
- Reduced from 3-5 searches to 2 focused searches per topic
- Search 1: Context & background (combines social media + news)
- Search 2: User insights & market opportunities
- Estimated 33-40% reduction in processing time

**Updated Time Estimates**
- Single trending topic: 1-2 minutes
- 10 trending topics: 10-20 minutes
- Total searches: 20 (was 30-50)

---

## v1.1 - 2026-01-11 - API Integration Update

### Major Updates

**Built-in TianAPI (Weibo)**
- Integrated TianAPI Weibo trending API
- API endpoint: https://apis.tianapi.com/weibohot/index
- No additional configuration required

---

## v1.0 - 2026-01-11 - Initial Release

### Core Features

- Fetch trending data from social media API
- Web search for background information
- AI-generated product ideas
- 100-point scoring system
- Generate HTML Dashboard

---

## Roadmap

### Planned Features

**Enhanced Data Analysis**
- Trend comparison vs. historical data
- Competitive analysis (auto-search Amazon/Etsy)
- Pricing suggestions based on market research

**Visualization Upgrades**
- Chart support (score distribution, category stats)
- Trend heat maps
- Export options (PDF, Excel)

**Automation**
- Scheduled monitoring (daily auto-analysis)
- Data persistence (build a product database)

---

## Contributors

- **Creator**: Claude Code Skills Framework
- **API Provider**: Apify (v2.0+), TianAPI (v1.x)
- **Data Source**: X (Twitter) trending topics (v2.0+)

---

## License

MIT License - Free to use and modify

---

**Thank you for using the X Trends Analyzer Skill!**
