"""
Combine and clean Worth Rises' prison and jail phone rate snapshots.

Source data: https://github.com/Worth-Rises/PrisonJailTelecomData
Each dated folder in that repository (for example, 2024/03-26-24) holds up to
three CSV files: state, county, and local. This script stacks every snapshot
into one long, tidy table and writes a few smaller files for beginners.

Usage:
    git clone https://github.com/Worth-Rises/PrisonJailTelecomData.git
    python clean_rate_data.py PrisonJailTelecomData ../data
"""
import glob
import os
import re
import sys

import pandas as pd


def snapshot_date(folder):
    """Folder names look like 07-20-22 (month-day-year). Use them as the snapshot date."""
    m = re.search(r"(\d\d)-(\d\d)-(\d\d)", folder)
    if not m:
        return None  # skips placeholder folders such as _blank
    month, day, year = (int(x) for x in m.groups())
    return pd.Timestamp(2000 + year, month, day)


def to_price(series):
    """Prices are published as text like '$3.15'. Strip the dollar sign and spaces, then convert to numbers."""
    return pd.to_numeric(series.astype(str).str.replace("$", "", regex=False).str.strip(), errors="coerce")


def load_all(source_dir):
    frames = []
    for folder in sorted(glob.glob(os.path.join(source_dir, "20*", "*", ""))):
        date = snapshot_date(folder)
        if date is None:
            continue
        # File names changed over time (state-07-20-22.csv vs. state.csv), so match on the prefix.
        for level in ("state", "county", "local"):
            files = glob.glob(os.path.join(folder, f"{level}*.csv"))
            if not files:
                continue  # some snapshots are missing a level (October 2025 has no county file)
            df = pd.read_csv(files[0], dtype=str)
            df.columns = [c.strip() for c in df.columns]
            df = df.apply(lambda col: col.str.strip())
            frames.append(pd.DataFrame({
                "snapshot_date": date.date(),
                "level": level,
                "state": df["state"],
                "county": df["county"].str.title(),
                "city": df["city"].str.title(),
                "vendor": df["provider_company"],
                "in_state_price_15min": to_price(df["in_state_rate"]),
                "out_of_state_price_15min": to_price(df["out_state_rate"]),
            }))
    return pd.concat(frames, ignore_index=True)


def main(source_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    data = load_all(source_dir)
    data.to_csv(os.path.join(out_dir, "all_snapshots_clean.csv"), index=False)

    latest = data["snapshot_date"].max()
    data[(data.snapshot_date == latest) & (data.level == "county")].drop(columns=["level", "city"]).to_csv(
        os.path.join(out_dir, f"county_jails_{latest}.csv"), index=False)
    data[(data.snapshot_date == latest) & (data.level == "state")].drop(columns=["level", "county", "city"]).to_csv(
        os.path.join(out_dir, f"state_prisons_{latest}.csv"), index=False)
    data[data.level == "state"].drop(columns=["level", "county", "city"]).to_csv(
        os.path.join(out_dir, "state_prisons_all_snapshots.csv"), index=False)
    print(f"{len(data):,} rows from {data.snapshot_date.nunique()} snapshots, {data.snapshot_date.min()} to {latest}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "PrisonJailTelecomData",
         sys.argv[2] if len(sys.argv) > 2 else "data")
