# Task 1: Data Cleaning and Preprocessing

**Dataset:** Netflix Movies and TV Shows (Kaggle)  
**Tool:** Python (Pandas)

## Files
- `netflix_titles.csv`: raw data
- `clean_netflix.py`: cleaning script
- `netflix_titles_cleaned.csv`: cleaned data

## Run
```
pip install pandas
python clean_netflix.py
```

## Summary of changes
- Checked missing values with `.isnull()`.
- Filled missing `director` (2634 originally), `cast_members` (825) and `country` (831) with `Unknown`.
- Moved 3 durations wrongly stored in `rating` to the duration field.
- Set missing ratings to `NR` and merged `UR` into `NR`.
- Left 10 missing `date_added` values blank rather than inventing dates.
- Checked for duplicate rows with `.drop_duplicates()`: none found.
- Trimmed extra spaces and stray commas in text and list columns.
- Converted `date_added` to datetime, saved as `dd-mm-yyyy`.
- Split `duration` into `duration_value` (integer) and `duration_unit` (`min` / `Season`).
- Renamed `type`, `cast`, `listed_in` to `content_type`, `cast_members`, `genres`.

**Result:** 8807 rows, 13 columns.

Note: CSV does not store data types, so use `pd.read_csv(..., parse_dates=["date_added"], dayfirst=True)` when reloading.
