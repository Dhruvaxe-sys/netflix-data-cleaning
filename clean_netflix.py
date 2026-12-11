import pandas as pd

df = pd.read_csv("netflix_titles.csv")
print("Before:", df.shape)
print(df.isnull().sum())

# Clean column headers
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df = df.rename(columns={"type": "content_type", "cast": "cast_members", "listed_in": "genres"})

# Trim extra spaces in text columns
for col in df.columns.drop("release_year"):
    df[col] = df[col].str.strip().str.replace(r"\s+", " ", regex=True)

# Remove duplicate rows
before = len(df)
df = df.drop_duplicates()
print("Duplicates removed:", before - len(df))

# Fix durations that were entered in the rating column
bad = df["rating"].str.contains("min", na=False)
df.loc[bad, "duration"] = df.loc[bad, "rating"]
df.loc[bad, "rating"] = pd.NA

# Standardize comma-separated lists (removes stray/empty commas)
def tidy(value):
    if pd.isna(value):
        return value
    return ", ".join(x.strip() for x in value.split(",") if x.strip())

for col in ["director", "cast_members", "country", "genres"]:
    df[col] = df[col].apply(tidy)

# Handle missing values
df["rating"] = df["rating"].replace("UR", "NR").fillna("NR")
for col in ["director", "cast_members", "country"]:
    df[col] = df[col].replace("", pd.NA).fillna("Unknown")

# Dates: parse to datetime (missing dates stay blank)
df["date_added"] = pd.to_datetime(df["date_added"], format="%B %d, %Y", errors="coerce")

# Split duration into a number and a unit
parts = df["duration"].str.extract(r"(\d+)\s*(\D+)")
df["duration_value"] = pd.to_numeric(parts[0]).astype("Int64")
df["duration_unit"] = parts[1].str.strip().replace("Seasons", "Season")
df = df.drop(columns="duration")

df["release_year"] = df["release_year"].astype(int)

print("After:", df.shape)
print(df.isnull().sum())
df.to_csv("netflix_titles_cleaned.csv", index=False, date_format="%d-%m-%Y")
