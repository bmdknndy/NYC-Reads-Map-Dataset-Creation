"""
Created 08/2025
@author: bmdknndy
"""

# %% Fetch and clean data
import os
from pathlib import Path
import pandas as pd
from nycschools import schools

print("Working directory:", os.getcwd())

# Set repo root 
ROOT = Path(__file__).resolve().parents[3]
out_dir = ROOT / "CreateMapAndDataSet" / "ProcessedData"
out_dir.mkdir(parents=True, exist_ok=True)

df = schools.load_school_demographics()

# Choose latest year of demo info for school list
latest_year = df["year"].max()
df_y = df[df["year"] == latest_year].copy()

print("Latest year:", latest_year)
print("Rows (latest year):", len(df_y))

# Keep only true elementary schools or pre-k center
elementary_levels = {"prek", "elementary", "k-6", "k-7", "k-8", "k-12"}

df_y["school_level_clean"] = df_y["school_level"].astype(str).str.strip().str.lower()

df_elem = df_y[df_y["school_level_clean"].isin(elementary_levels)].copy()

print("Levels included:", sorted(df_elem["school_level_clean"].unique()))
print("Rows (K–5-serving, latest year only):", len(df_elem))

# Build final table
schools_df = df_elem[["dbn", "district", "boro", "school_name"]].copy()

schools_df["school_name"] = schools_df["school_name"].astype(str).str.strip()
schools_df["boro"] = schools_df["boro"].astype(str).str.strip()
schools_df["district"] = pd.to_numeric(schools_df["district"], errors="coerce").astype("Int64")

schools_df = (
    schools_df.drop_duplicates(subset=["dbn"])
              .sort_values(["boro", "district", "school_name"])
              .reset_index(drop=True)
)

schools_df.head(20)

# Save final table
out_path = out_dir / f"NYC_ElementaryServing_Schools_{latest_year}.csv"
schools_df.to_csv(out_path, index=False)
print("Saved to:", out_path.resolve())


