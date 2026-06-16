import pandas as pd

# Load the CSV into a "DataFrame" (like a spreadsheet in Python)
df = pd.read_csv("data/incidents.csv")

# How many rows and columns?
print("Shape:", df.shape)

# Show first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Count tickets per category
print("\nTickets per category:")
print(df["category"].value_counts())

# Count tickets per priority
print("\nTickets per priority:")
print(df["priority"].value_counts())

# Show all Security + High priority tickets
urgent = df[(df["category"] == "Security") & (df["priority"] == "High")]
print(f"\nUrgent Security tickets: {len(urgent)}")
print(urgent["text"].head(5))