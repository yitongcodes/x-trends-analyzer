# API Configuration Guide - X Trends Analyzer

## Current Configuration

### Apify X Trends Scraper

**Actor ID**: `21oef9diXB9FMTRd9`
**Actor Console**: https://console.apify.com/actors/21oef9diXB9FMTRd9
**API Docs**: https://docs.apify.com/api/v2

### Xquik X Tweet Scraper

**Actor**: https://apify.com/xquik/x-tweet-scraper
**REST ID**: `xquik~x-tweet-scraper`

### Xquik X Follower Scraper

**Actor**: https://apify.com/xquik/x-follower-scraper
**REST ID**: `xquik~x-follower-scraper`

### Getting Your API Token

1. Sign up at https://apify.com
2. Go to https://console.apify.com/settings/integrations
3. Store the token in `APIFY_TOKEN`
4. Never paste it into chat, logs, files, or URLs

### API Features

- **Global Coverage**: Supports 60+ countries and major cities
- **Location Targeting**: Specify country or city for localized trends
- **Real-time Data**: Fetches current X (Twitter) trending topics
- **Post Validation**: Samples posts matching selected trends
- **Audience Context**: Samples followers for relevant accounts

---

## How the API Works

### Step 1: Run the Actor

Start a new actor run with your desired location:

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?waitForFinish=120" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"location":"Worldwide"}'
```

**Parameters**:
- `Authorization` header (required): `Bearer ${APIFY_TOKEN}`
- `waitForFinish` (optional): Seconds to wait for completion (max 300). Defaults to async if omitted.
- Request body `location`: Location for trends (see Location Options below)

**Response Structure**:
```json
{
  "data": {
    "id": "runId123",
    "status": "SUCCEEDED",
    "defaultDatasetId": "datasetId456",
    "startedAt": "2026-02-17T10:00:00.000Z",
    "finishedAt": "2026-02-17T10:01:30.000Z",
    "stats": {
      "durationMillis": 90000
    }
  }
}
```

### Step 2: Get Dataset Items

Once the run status is `SUCCEEDED`, fetch results using the `defaultDatasetId`:

```bash
curl -sS \
  "https://api.apify.com/v2/datasets/datasetId456/items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}"
```

**Alternative**: Use the run ID directly to get items:
```bash
curl -sS \
  "https://api.apify.com/v2/actor-runs/runId123/dataset/items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}"
```

### Step 3: Poll for Completion (if waitForFinish is not used)

```bash
# Check run status
curl -sS \
  "https://api.apify.com/v2/actor-runs/runId123" \
  -H "Authorization: Bearer ${APIFY_TOKEN}"

# status values: READY, RUNNING, SUCCEEDED, FAILED, ABORTING, ABORTED, TIMING-OUT, TIMED-OUT
# Poll every 10-15 seconds until status is SUCCEEDED
```

---

## Response Data Format

The dataset returns an array of trending topic objects:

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
  },
  {
    "rank": 2,
    "name": "Another Trend",
    "tweetVolume": "89.5K",
    "tweetCount": 89500,
    "url": "https://x.com/search?q=Another+Trend",
    "location": "Worldwide",
    "scrapedAt": "2026-02-17T10:00:00.000Z"
  }
]
```

### Field Reference

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| rank | Number | Trending rank position | 1 |
| name | String | Trending keyword or hashtag | "#TrendingTopic" |
| tweetVolume | String | Formatted tweet volume | "125K" |
| tweetCount | Number | Raw tweet count (may be absent) | 125000 |
| url | String | Direct X search URL for this trend | "https://x.com/search?q=..." |
| location | String | Geographic scope | "Worldwide" |
| scrapedAt | String | ISO timestamp of scrape | "2026-02-17T10:00:00.000Z" |

**Note**: Exact field names may vary between actor versions. If fields differ from above, inspect the first item and adapt parsing accordingly.

### Data Parsing Rules

1. **Rank**: Use `rank` field; fall back to array index + 1
2. **Keyword**: Use `name` field
3. **Volume**: Use `tweetVolume` (string) or `tweetCount` (number)
4. **URL**: Use `url` field if available for linking in dashboard
5. **Location**: Use `location` field for dashboard context

---

## Location Options

The actor supports a wide range of locations. Common examples:

| Location String | Description |
|-----------------|-------------|
| "Worldwide" | Global trending topics |
| "United States" | US trends |
| "United Kingdom" | UK trends |
| "Canada" | Canadian trends |
| "Australia" | Australian trends |
| "New York" | New York City trends |
| "London" | London trends |
| "Los Angeles" | LA trends |

For a full list of supported locations, check the actor's input schema on Apify.

---

## Validate Selected Trends

Before every POST request:

1. Open the Actor's Apify page.
2. Read the current pricing.
3. Show the exact input and limits.
4. Get explicit user approval.
5. Do not run the Actor without approval.

Inspect X Tweet Scraper's current input schema:

```bash
curl -sS \
  "https://api.apify.com/v2/actors/xquik~x-tweet-scraper/builds/default" \
  | jq -r '.data.inputSchema' \
  | jq .
```

After approval, validate selected trends with a bounded sample:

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

`maxItems` caps the whole run. Replace the example terms with discovered
trends. Separate diagnostic and run-report records before analysis.

## Add Optional Audience Context

Inspect X Follower Scraper's current input schema:

```bash
curl -sS \
  "https://api.apify.com/v2/actors/xquik~x-follower-scraper/builds/default" \
  | jq -r '.data.inputSchema' \
  | jq .
```

After approval, sample followers for a relevant creator or brand:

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

Use target metadata for context. Never describe a sample as the full audience.
Separate diagnostic and run-report records before analysis.

---

## API Usage and Charges

### Run Approval

- Actor runs can incur charges.
- Actor pricing can change.
- Read live pricing before each run.
- Get explicit approval for the exact Actor, input, and limits.

### Recommendations

- Limit analysis to top 10-15 topics per run to save time
- Avoid running the actor more than a few times per day
- Use `maxItems` and `maxItemsPerTarget` for Xquik Actors
- Consider caching results if you need multiple analyses within minutes

---

## Updating the API Token

Update the `APIFY_TOKEN` environment variable:

```bash
export APIFY_TOKEN=your_new_token
```

Do not send the token through chat or command arguments.

---

## API Endpoint Reference

Send the token through the `Authorization` header.

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Run Trends Actor | POST | `https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs` |
| Get run status | GET | `https://api.apify.com/v2/actor-runs/{runId}` |
| Get dataset items | GET | `https://api.apify.com/v2/datasets/{datasetId}/items` |
| Get run dataset | GET | `https://api.apify.com/v2/actor-runs/{runId}/dataset/items` |
| Run X Tweet Scraper | POST | `https://api.apify.com/v2/actors/xquik~x-tweet-scraper/run-sync-get-dataset-items` |
| Run X Follower Scraper | POST | `https://api.apify.com/v2/actors/xquik~x-follower-scraper/run-sync-get-dataset-items` |

---

## Testing the API

### Command Line Test

```bash
# Run the actor and wait for completion
curl -sS -X POST \
  "https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?waitForFinish=120" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"location": "United States"}'
```

Run this command only after the paid-run approval gate.

### Expected Result

- Response contains `data.status === "SUCCEEDED"`
- `data.defaultDatasetId` is populated
- Dataset items contain trending topics array

### Using Mock Data for Testing

To test without starting an Actor run, use the mock data file:
```
x-mock-data.json
```

This file contains 15 simulated X trending topics matching the expected Apify output format.

---

## Troubleshooting

### Issue 1: 401 Unauthorized

**Possible Causes**:
- Invalid or expired API token

**Solutions**:
1. Verify your token at https://console.apify.com/settings/integrations
2. Generate a new token if needed

### Issue 2: 402 Payment Required / Insufficient Credits

**Possible Causes**:
- The Apify account cannot cover the requested run

**Solutions**:
1. Review the Actor's live pricing
2. Review the Apify account's billing status
3. Use mock data for testing

### Issue 3: Actor Run Timeout

**Possible Causes**:
- Actor taking longer than `waitForFinish` value
- High platform load

**Solutions**:
1. Increase `waitForFinish` to 300 seconds
2. Switch to async mode and poll manually
3. Check Apify status page for platform issues

### Issue 4: Empty Dataset

**Possible Causes**:
- Actor ran but found no trends
- Location parameter not recognized

**Solutions**:
1. Try "Worldwide" as the location
2. Check the actor's input schema for valid location names
3. Run the actor manually from the Apify console

---

## Support Resources

**Apify Support**:
- Documentation: https://docs.apify.com
- Community Forum: https://community.apify.com
- Status Page: https://status.apify.com

**Skill Issue Feedback**:
- Ask Claude directly in conversation
- Check official Claude Code documentation

---

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.

**Last Updated**: 2026-07-27
**API Provider**: Apify
**Actor IDs**: `21oef9diXB9FMTRd9`, `xquik~x-tweet-scraper`, `xquik~x-follower-scraper`
**Skill Version**: 2.1
