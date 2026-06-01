
# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# %%
df = pd.read_csv("chennai_data.csv")

df.head()

# %%
# Rainfall vs Dengue
sns.scatterplot(x='rainfall_mm', y='dengue_cases', data=df)
plt.title("Rainfall vs Dengue Cases (Chennai)")
plt.show()

# %%
# Temperature vs Malaria
sns.scatterplot(x='temperature_c', y='malaria_cases', data=df)
plt.title("Temperature vs Malaria Cases (Chennai)")
plt.show()

# %%
# Area-wise Dengue
df.groupby('area')['dengue_cases'].sum().plot(kind='bar')
plt.title("Area-wise Dengue Cases")
plt.show()

# %%
# Monthly trend
sns.lineplot(x='month', y='dengue_cases', data=df)
plt.xticks(rotation=45)
plt.title("Monthly Dengue Trend")
plt.show()
