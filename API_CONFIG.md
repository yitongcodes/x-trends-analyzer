# API Configuration Guide - X Trends Analyzer

## Current Configuration

### Apify X Trends Scraper

**Actor ID**: `21oef9diXB9FMTRd9`
**Actor Console**: https://console.apify.com/actors/21oef9diXB9FMTRd9
**API Docs**: https://docs.apify.com/api/v2

### Getting Your API Token

1. Sign up at https://apify.com
2. Go to https://console.apify.com/settings/integrations
3. Copy your default API token (format: `apify_api_xxxxxxxxxx`)

### API Features

- **Global Coverage**: Supports 60+ countries and major cities
- **Location Targeting**: Specify country or city for localized trends
- **Real-time Data**: Fetches current X (Twitter) trending topics
- **Dataset Storage**: Results stored on Apify platform for 7 days by default
- **Free Tier**: Available with limited monthly credits

---

## How the API Works

### Step 1: Run the Actor

Start a new actor run with your desired location:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?token=YOUR_APIFY_TOKEN&waitForFinish=120" \
  -H "Content-Type: application/json" \
  -d '{"location": "Worldwide"}'
```

**Parameters**:
- `token` (required): Your Apify API token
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
curl -s "https://api.apify.com/v2/datasets/datasetId456/items?token=YOUR_APIFY_TOKEN"
```

**Alternative**: Use the run ID directly to get items:
```bash
curl -s "https://api.apify.com/v2/actor-runs/runId123/dataset/items?token=YOUR_APIFY_TOKEN"
```

### Step 3: Poll for Completion (if waitForFinish is not used)

```bash
# Check run status
curl -s "https://api.apify.com/v2/actor-runs/runId123?token=YOUR_APIFY_TOKEN"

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

## API Usage and Credits

### Credit Consumption

- Each actor run consumes Apify compute units (credits)
- Typical run: 1-3 minutes, consuming a small number of compute units
- Monitor usage at: https://console.apify.com/billing

### Free Tier Limits

- Apify free tier includes limited monthly compute units
- Sufficient for occasional daily analysis
- Upgrade to a paid plan for higher frequency usage

### Recommendations

- Limit analysis to top 10-15 topics per run to save time
- Avoid running the actor more than a few times per day
- Consider caching results if you need multiple analyses within minutes

---

## Updating the API Token

If you need to update your token, either:

1. Provide the new token when the skill prompts for it
2. Update the `APIFY_TOKEN` environment variable:
   ```bash
   export APIFY_TOKEN=your_new_token
   ```
3. Or directly pass the token in your request to Claude:
   ```
   Analyze X trends using my Apify token: apify_api_xxxxx
   ```

---

## API Endpoint Reference

All endpoints use your API token as a query parameter.

| Operation | Method | Endpoint |
|-----------|--------|----------|
| Run actor | POST | `https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?token=TOKEN` |
| Get run status | GET | `https://api.apify.com/v2/actor-runs/{runId}?token=TOKEN` |
| Get dataset items | GET | `https://api.apify.com/v2/datasets/{datasetId}/items?token=TOKEN` |
| Get run dataset | GET | `https://api.apify.com/v2/actor-runs/{runId}/dataset/items?token=TOKEN` |
| List runs | GET | `https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?token=TOKEN` |
| Abort run | POST | `https://api.apify.com/v2/actor-runs/{runId}/abort?token=TOKEN` |

---

## Testing the API

### Command Line Test

```bash
# Run the actor and wait for completion
curl -s -X POST \
  "https://api.apify.com/v2/acts/21oef9diXB9FMTRd9/runs?token=YOUR_TOKEN&waitForFinish=120" \
  -H "Content-Type: application/json" \
  -d '{"location": "United States"}'
```

### Expected Result

- Response contains `data.status === "SUCCEEDED"`
- `data.defaultDatasetId` is populated
- Dataset items contain trending topics array

### Using Mock Data for Testing

If you want to test without consuming API credits, use the mock data file:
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
- Free tier credits exhausted

**Solutions**:
1. Upgrade to a paid Apify plan
2. Wait for monthly credit reset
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

**Last Updated**: 2026-02-17
**API Provider**: Apify
**Actor ID**: 21oef9diXB9FMTRd9
**Skill Version**: 2.0
