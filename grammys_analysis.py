# Grammys Website Performance Analysis
# Did splitting the site into Grammys.com and RecordingAcademy.com improve engagement?

# ---- Setup ----
import pandas as pd
import plotly.express as px

# Load both websites' data
full_df = pd.read_csv('datasets/grammy_live_web_analytics.csv')
rec_academy = pd.read_csv('datasets/ra_live_web_analytics.csv')

display(full_df.head())
display(rec_academy.head())

# ---- Task 3: daily visitors line chart ----
fig = px.line(
    full_df,
    x='date',
    y='visitors',
    title='Daily Visitors on Grammys Website',
    labels={'date': 'Date', 'visitors': 'Number of Visitors'},
)
fig.show()

# ---- Task 4: show night vs. regular days ----
full_df.groupby('awards_night')['visitors'].mean()
# 0 (regular day) -> ~32,388   |   1 (show night) -> ~1,389,590

# ---- Task 5: split before/after Feb 2022 ----
combined_site = full_df[full_df['date'] < '2022-02-01']
grammys = full_df[full_df['date'] >= '2022-02-01']

combined_site = combined_site.copy()
grammys = grammys.copy()
print(combined_site.shape)   # (1857, 8)

# ---- Task 6: pages per session ----
frames = [combined_site, grammys, rec_academy]

for df in frames:
    df['pages_per_session'] = df['pageviews'] / df['sessions']

fig_combined = px.line(combined_site, x='date', y='pages_per_session',
    title='Pages Per Session - Combined Site (Pre-Split)',
    labels={'date': 'Date', 'pages_per_session': 'Pages Per Session'})
fig_combined.show()

fig_grammys = px.line(grammys, x='date', y='pages_per_session',
    title='Pages Per Session - Grammys.com',
    labels={'date': 'Date', 'pages_per_session': 'Pages Per Session'})
fig_grammys.show()

fig_rec = px.line(rec_academy, x='date', y='pages_per_session',
    title='Pages Per Session - Recording Academy (Post-Split)',
    labels={'date': 'Date', 'pages_per_session': 'Pages Per Session'})
fig_rec.show()

# ---- Task 7: bounce rate function ----
def bounce_rate(dataframe):
    sum_bounced = dataframe['bounced_sessions'].sum()
    sum_sessions = dataframe['sessions'].sum()
    return 100 * sum_bounced / sum_sessions

site_names = ['Combined Site', 'Grammys', 'Recording Academy']
for df, name in zip(frames, site_names):
    rate = bounce_rate(df)
    print(f'Bounce Rate for {name}: {rate:.2f}%')
# Combined 41.58% | Grammys 40.16% | Recording Academy 33.67%

# ---- Average time on site ----
for df, name in zip(frames, site_names):
    avg_time = df['avg_session_duration_secs'].mean()
    print(f'Average Time on Site for {name}: {avg_time:.2f} seconds')
# Combined 102.85s | Grammys 82.99s | Recording Academy 128.50s

# ---- Task 8: age demographics ----
age_grammys = pd.read_csv('datasets/grammys_age_demographics.csv')
age_tra = pd.read_csv('datasets/tra_age_demographics.csv')

age_tra['website'] = 'Recording Academy'
age_grammys['website'] = 'Grammys'

age_df = pd.concat([age_grammys, age_tra])
display(age_df)

fig_age = px.bar(
    age_df,
    x='age_group',
    y='pct_visitors',
    color='website',
    barmode='group',
    title='Percentage of Visitors by Age Group and Website',
    labels={'age_group': 'Age Group', 'pct_visitors': 'Percentage of Visitors',
            'website': 'Website'},
)
fig_age.show()