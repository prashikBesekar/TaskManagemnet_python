import pandas as pd
df = pd.DataFrame({
    'order_id': [1, 2, 3],
    'order_date': ['2024-01-01', '2024-03-15', '2024-06-10']
})

df['order_date'] = pd.to_datetime(df['order_date'])

# Extract year/month/day
df['year'] = df['order_date'].dt.year
df['month'] = df['order_date'].dt.month
df['day'] = df['order_date'].dt.day
df['day_of_week'] = df['order_date'].dt.day_name()
df['is_weekend'] = df['order_date'].dt.dayofweek >= 5
df['quarter'] = df['order_date'].dt.quarter
df['day_of_year'] = df['order_date'].dt.dayofyear
df['week_of_year'] = df['order_date'].dt.isocalendar().week
df['is_leap_year'] = df['order_date'].dt.is_leap_year

print(df)
