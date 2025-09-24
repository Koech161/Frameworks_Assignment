import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load cleaned data
df = pd.read_csv('data/cleaned_metadata.csv')

st.title("CORD-19 Data Explorer")
st.markdown("Explore COVID-19 Research Trends from the CORD-19 Dataset")

# Year range selector
year_min = int(df['year'].min())
year_max = int(df['year'].max())
year_range = st.slider("Select publication year range", year_min, year_max, (2020, 2021))

filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Plot: Publications over time
pubs_per_year = filtered_df['year'].value_counts().sort_index()

st.subheader("Publications by Year")
fig, ax = plt.subplots()
ax.bar(pubs_per_year.index, pubs_per_year.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Top journals
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# WordCloud of titles
st.subheader("Common Words in Paper Titles")
text = ' '.join(filtered_df['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
fig_wc, ax_wc = plt.subplots(figsize=(12, 6))
ax_wc.imshow(wordcloud, interpolation='bilinear')
ax_wc.axis('off')
st.pyplot(fig_wc)

# Show data sample
st.subheader("Sample of the Data")
st.dataframe(filtered_df[['title', 'authors', 'journal', 'publish_time']].sample(10))
