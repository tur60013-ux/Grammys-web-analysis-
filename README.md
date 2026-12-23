# Grammys Website Performance Analysis

**Tools:** Python · pandas · Plotly

## Question
The Recording Academy split its website into two sites: **Grammys.com** and **RecordingAcademy.com**. Did the split improve user engagement?

## What I did
1. Loaded daily web-analytics data for both sites with pandas
2. Plotted daily visitors to find traffic spikes
3. Compared average visitors on Grammy show night vs. regular days with `groupby`
4. Split the data at the February 2022 split date into **before** and **after**
5. Calculated three engagement metrics for each site:
   - **Pages per session** = pageviews ÷ sessions
   - **Bounce rate** = bounced sessions ÷ sessions × 100 (written as a reusable function)
   - **Average time on site**
6. Combined age-demographic files with `pd.concat` and compared the two audiences
7. Wrote a business memo summarizing the findings

## Key findings
| Metric | Combined site (before) | Grammys.com (after) | RecordingAcademy.com (after) |
|---|---|---|---|
| Bounce rate | 41.6% | 40.2% | **33.7%** |
| Avg. time on site | 103 sec | 83 sec | **128.5 sec** |

- **Show night brings ~42x normal traffic** (~1.39M vs. ~32K visitors)
- **RecordingAcademy.com engagement improved**: lower bounce rate and **25% longer visits**
- **Grammys.com** became quick, high-intent visits (winners, news, clips)
- Pages per session stayed about the same after the split

## Recommendation
The split worked for audience segmentation, but traffic still depends heavily on one night a year. The next step would be a statistical test to confirm the changes are significant, and a plan to keep visitors engaged year-round.

## Files
- `grammys_analysis.py`: full analysis code
