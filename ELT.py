print("ELT Pipeline Started Successfully!")
import pandas as pd
import zipfile
import os

# STEP 1: Define paths

zip_file = r"C:\Users\Vishwajeet Pawar\Downloads\archive.zip"

data_folder = r"C:\Users\Vishwajeet Pawar\Desktop\End-to-End Supply Chain & Logistics Performance Analytics\data"

extract_folder = os.path.join(data_folder, "extracted_files")

# STEP 2: Create extracted_files folder

os.makedirs(extract_folder, exist_ok=True)

print("Extraction folder created successfully!")

# STEP 3: Extract ZIP file

with zipfile.ZipFile(zip_file, "r") as zip_ref:
    zip_ref.extractall(extract_folder)

print("ZIP file extracted successfully!")

# STEP 4: Read CSV files using Pandas

df_supply_chain = pd.read_csv(
    os.path.join(extract_folder, "DataCoSupplyChainDataset.csv"),
    encoding="latin1"
)

df_description = pd.read_csv(
    os.path.join(extract_folder, "DescriptionDataCoSupplyChain.csv"),
    encoding="latin1"
)

df_access_logs = pd.read_csv(
    os.path.join(extract_folder, "tokenized_access_logs.csv"),
    encoding="latin1"
)

# STEP 5: Display dataset information

print("\nSupply Chain Dataset:", df_supply_chain.shape)
print(df_supply_chain.head())

print("\nDescription Dataset:", df_description.shape)
print(df_description.head())

print("\nAccess Logs Dataset:", df_access_logs.shape)
print(df_access_logs.head())

print("\nAll datasets loaded successfully!")
