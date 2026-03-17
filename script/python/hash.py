import pandas as pd
import hashlib

# Load the Excel file
df = pd.read_excel(r"D:\FAMILY HEALTH INTERNATIONAL\Vietnam SI - EpiC\3.1 CLIN 1\3.1.3 Treat\18. eLMIS related\eLMIS triangulation\1. Site visit\2. Sep2025\Site to VSS list.xlsx")

# Pick the column you want to hash, e.g., "ID"
def md5_hash(x):
    if pd.isna(x):  # Handle missing values
        return None
    return hashlib.md5(str(x).encode()).hexdigest()

# Apply hashing to the column
df["SO_SO_BHXH"] = df["SO_SO_BHXH"].apply(md5_hash)
df["NGAY_DAY"] = ""
df["KY_TK"] = "20252"

# Save back to Excel
df.to_excel(r"D:\FAMILY HEALTH INTERNATIONAL\Vietnam SI - EpiC\3.1 CLIN 1\3.1.3 Treat\18. eLMIS related\eLMIS triangulation\1. Site visit\2. Sep2025\Site to VSS list_hashed.xlsx", index=False)
