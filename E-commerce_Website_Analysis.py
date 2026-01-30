# ================================
# E-COMMERCE WEBSITE ANALYSIS
# ================================

# 1. Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 2. Load Dataset
# Replace the file name with your actual CSV file
df = pd.read_csv("ecommerce_data.csv")

# 3. Basic Data Exploration
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# 4. Data Cleaning
# Remove duplicate rows
df = df.drop_duplicates()

# Convert timestamp to datetime (if exists)
if 'timestamp' in df.columns:
    df['timestamp'] = pd.to_datetime(df['timestamp'])

# 5. Conversion Rate Analysis
total_sessions = df['session_id'].nunique()
total_purchases = df[df['event_type'] == 'purchase']['session_id'].nunique()

conversion_rate = (total_purchases / total_sessions) * 100

print("\nConversion Rate:")
print(f"{conversion_rate:.2f}%")

# 6. Cart Abandonment Analysis
cart_users = df[df['event_type'] == 'add_to_cart']['user_id'].nunique()
purchase_users = df[df['event_type'] == 'purchase']['user_id'].nunique()

cart_abandonment_rate = ((cart_users - purchase_users) / cart_users) * 100

print("\nCart Abandonment Rate:")
print(f"{cart_abandonment_rate:.2f}%")

# 7. Most Visited Pages
most_visited_pages = (
    df[df['event_type'] == 'view']
    .groupby('page_url')
    .size()
    .sort_values(ascending=False)
)

print("\nTop 10 Most Visited Pages:")
print(most_visited_pages.head(10))

# 8. Conversion by Device
device_conversion = (
    df[df['event_type'] == 'purchase']
    .groupby('device')['session_id']
    .nunique()
)

print("\nPurchases by Device:")
print(device_conversion)

# 9. Visualization

# Top 10 Most Visited Pages
most_visited_pages.head(10).plot(kind='bar')
plt.title("Top 10 Most Visited Pages")
plt.xlabel("Page URL")
plt.ylabel("Number of Visits")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# Conversion vs Cart Abandonment
plt.bar(['Conversion Rate', 'Cart Abandonment Rate'],
        [conversion_rate, cart_abandonment_rate])
plt.title("Conversion vs Cart Abandonment")
plt.ylabel("Percentage")
plt.show()

# 10. Final Insights
print("\nKey Insights:")
print("- Conversion rate indicates overall website performance.")
print("- High cart abandonment suggests checkout or pricing issues.")
print("- Few pages receive most traffic; optimize them for sales.")
print("- Device-based differences affect user behavior.")
