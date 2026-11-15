import pandas as pd

df = pd.read_csv("students (1).csv")
print(df)
print(df.head())
print(df.columns)
print(df.info())
print(df.isnull().sum())
print(df.tail())
print(df.sample(3))
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())
print(df.describe())
print(df.memory_usage(deep=True))
print(df["City"].unique())
print(df["City"].nunique())
print(df["City"].value_counts())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df["Score"])
print(df[["Student", "Score"]])
print(df.loc[0:2, ["Student", "Score"]])
df["Score"] = pd.to_numeric(df["Score"])
df["Attendance"] = pd.to_numeric(df["Attendance"])
print(df[df["Score"] >= 80])
print(df[(df["Score"] >= 80) & (df["Attendance"] >= 75)])
print(df[df["City"].isin(["Lahore", "Karachi"])])
print(df['Score'].count())
print(df['Score'].sum())
print(df['Score'].mean())
print(df['Score'].median())
print(df['Score'].mode())
print(df['Score'].min())
print(df['Score'].max())
print(df['Score'].count())
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.show()
df['Study_Hours'] = df['Study_Hours'].fillna(df['Study_Hours'].mean())
print(df)
df = df.drop_duplicates()
print(df)
df = df.rename(columns={'Study_Hours': 'Hours'})
print(df)
print(df.columns)
df['Age'] = df['Age'].astype(int)
print(df.dtypes)
df = df.reset_index(drop=True)
print(df)
df = df.sort_values('Score', ascending=False)
df['Result'] = df['Score'].apply(lambda x: 'High' if x >= 80 else 'Normal')
print(df)
df['Passed_Num'] = df['Passed'].str.strip("'").map({'Yes': 1, 'No': 0})
print(df)
df = df.assign(Score_Percent=df['Score'])
print(df)
print(df['Student'].str.upper())
print(df['Student'].str.lower())
print(df['Student'].str.strip())
print(df['City'].replace({'Lahore': 'LHR'}))
print(df['Score'].std())
print(df['Score'].quantile([0.25, 0.50, 0.75]))
print(df.groupby('City')['Score'].mean())
print(df.groupby('City').agg(
    Avg_Score=('Score', 'mean'),
    Max_Score=('Score', 'max'),
    Avg_Attendance=('Attendance', 'mean'),
    Students=('Student', 'count')
))
print(df.nlargest(3, 'Score'))
print(df.nsmallest(3, 'Score'))
print(df['Score'].rank(ascending=False))
print(df.corr(numeric_only=True))
print(df['Score'].cumsum())
print(df['Score'].diff())
print(df['Score'].pct_change())
print(df['Score'].clip(50, 90))
print(df['Score'].round(2))
print(df.sort_index())
df_copy = df.copy()
print(df_copy)

df.to_csv("clean.csv", index=False)
df1 = df.iloc[:4]
df2 = df.iloc[4:]

combined = pd.concat([df1, df2], ignore_index=True)
print(combined)

print(combined)
students = df[['Student', 'Score']]

fees = pd.DataFrame({
    'Student': ["'Ali'", "'Sara'", "'Ayesha'"],
    'Fee': [5000, 6000, 5500]
})

merged = pd.merge(students, fees, on='Student', how='left')

print(merged)
import matplotlib.pyplot as plt
plt.bar(df['Student'], df['Score'])

plt.title('Student Scores')
plt.xlabel('Student')
plt.ylabel('Score')

plt.show()
plt.scatter(df['Hours'], df['Score'])

plt.title('Study Hours vs Score')
plt.xlabel('Study Hours')
plt.ylabel('Score')

plt.show()
plt.figure(figsize=(7,4))
plt.title('Student Scores')
plt.xlabel('Student')
plt.ylabel('Score')
plt.grid(True)
plt.tight_layout()
plt.show()
plt.savefig('chart.png', dpi=300)
plt.title('Student Scores')
plt.xlabel('Student')
plt.ylabel('Score')

plt.grid(True)
plt.legend()

plt.show()
plt.hist(df['Score'], bins=5)

plt.title('Score Distribution')
plt.xlabel('Score')
plt.ylabel('Number of Students')

plt.show()
city_avg = df.groupby('City')['Score'].mean().sort_values()

print(city_avg)
plt.plot(city_avg.index, city_avg.values, marker='o')

plt.title('Average Score by City')
plt.xlabel('City')
plt.ylabel('Average Score')

plt.show()
plt.barh(city_avg.index, city_avg.values)

plt.title('Average Score by City')
plt.xlabel('Average Score')
plt.ylabel('City')

plt.show()
plt.boxplot(df['Score'])

plt.title('Score Distribution')
plt.ylabel('Score')

plt.show()
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('students (1).csv')

print(df.info())
print(df.isnull().sum())

df['Study_Hours'] = df['Study_Hours'].fillna(df['Study_Hours'].mean())

df = df.drop_duplicates()

high = df[df['Score'] >= 80].sort_values('Score', ascending=False)

city_avg = df.groupby('City')['Score'].mean().sort_values()

print(high[['Student', 'Score']])
print(city_avg)

plt.bar(city_avg.index, city_avg.values)

plt.title('Average Score by City')
plt.xlabel('City')
plt.ylabel('Average Score')

plt.tight_layout()
plt.show()


