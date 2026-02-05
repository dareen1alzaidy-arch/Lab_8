import pandas as pd

rows = [
    {"user": "U1", "day": "2024-01-01", "product": "A", "clicked": 1},
    {"user": "U1", "day": "2024-01-01", "product": "A", "clicked": 1}, # Exact duplicate
    {"user": "U1", "day": "2024-01-01", "product": "B", "clicked": 0},
    {"user": "U2", "day": "2024-01-02", "product": "A", "clicked": 1},
]
df = pd.DataFrame(rows)

# 1) Remove exact full-row duplicates
df_cleaned = df.drop_duplicates().reset_index(drop=True)

# 2) Apply uniqueness rule: (user, day, product)
df_unique = df_cleaned.drop_duplicates(subset=["user", "day", "product"])

# 3) Aggregate to user-level features
user_features = df_unique.groupby("user").agg(
    event_count=("product", "count"),
    ever_clicked=("clicked", "max")
).reset_index()

print("--- Cleaned Unique Events ---")
print(df_unique)
print("\n--- User-Level Features ---")
print(user_features)