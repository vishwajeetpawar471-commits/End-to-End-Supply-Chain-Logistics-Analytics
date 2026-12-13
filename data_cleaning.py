
import pandas as pd
import os

print("===== DATA CLEANING STARTED =====")

# STEP 1: Load raw dataset
input_path = r"data/extracted_files/DataCoSupplyChainDataset.csv"

df = pd.read_csv(input_path, encoding="latin1")

print("Original Shape:", df.shape)

# STEP 2: Remove completely empty columns
df = df.dropna(axis=1, how="all")

# STEP 3: Handle missing customer last names
df["Customer Lname"] = df["Customer Lname"].fillna("Unknown")

# STEP 4: Convert date columns
date_columns = [
    "order date (DateOrders)",
    "shipping date (DateOrders)"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# STEP 5: Convert zipcode columns
for col in ["Customer Zipcode", "Order Zipcode"]:
    df[col] = df[col].astype("Int64").astype("string")

# STEP 6: Check duplicates
print("Duplicate Records:", df.duplicated().sum())

# STEP 7: Check missing values
print("\nMissing Values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# STEP 8: Create processed folder
output_folder = r"data/processed"
os.makedirs(output_folder, exist_ok=True)

# STEP 9: Save cleaned dataset
output_path = os.path.join(
    output_folder,
    "supply_chain_cleaned.csv"
)

df.to_csv(output_path, index=False)

# STEP 10: Final verification
print("\nOriginal Columns: 53")
print("Cleaned Columns:", df.shape[1])
print("Cleaned Shape:", df.shape)

print("\n===== DATA CLEANING COMPLETED =====")
print("Saved at:", output_path)
