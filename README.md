# Prison and Jail Phone Rates: Training Data

Materials for a hands-on session on turning a data question into a chart with an AI tool. Everything here comes from [Worth Rises' public prison and jail telecom data](https://github.com/Worth-Rises/PrisonJailTelecomData), reformatted so it's easier to work with. For current data and the full methodology, use the original repository.

## Start here (nothing to install)

1. **Download a data file.** Open the `data` folder, click `county_jails_2026-01-14.csv`, then click the download button (the arrow icon near the top right of the file view).
2. **Open Claude** at [claude.ai](https://claude.ai) and start a new chat.
3. **Upload the file** using the paperclip or + button in the message box.
4. **Copy a prompt** from [PROMPTS.md](PROMPTS.md), paste it in, and send.
5. **Check one number.** Open the CSV you downloaded, find one county, and confirm Claude shows the same price.

If Claude says it can't create files or charts, go to **Settings > Capabilities** and make sure **Code execution and file creation** is turned on.

## What's in this repository

| Folder or file | What it is | Who it's for |
|---|---|---|
| `data/county_jails_2026-01-14.csv` | Every county jail in the latest snapshot (1,085 rows) | Everyone: start here |
| `data/state_prisons_2026-01-14.csv` | Every state prison system in the latest snapshot | Everyone |
| `data/state_prisons_all_snapshots.csv` | State prison prices at all 51 snapshots, July 2022 to January 2026 | Stretch |
| `data/all_snapshots_clean.csv` | Every state, county, and local price at every snapshot (about 62,000 rows) | Advanced |
| `raw_example/` | The original files exactly as published, plus a highlighted spreadsheet showing their quirks | Anyone curious |
| `code/clean_rate_data.py` | The script that turns the original files into the clean ones | Advanced |
| `examples/` | Finished charts made from this data | Everyone: what "done" can look like |
| [PROMPTS.md](PROMPTS.md) | Starter prompts by level | Everyone |
| [DATA_DICTIONARY.md](DATA_DICTIONARY.md) | What each column means and what to watch out for | Everyone |

## Before you trust a number

This data is scraped from vendor websites, so it has gaps and quirks. The short version:

- **Prices are what vendors post publicly.** They may not match what people are actually charged.
- **Collection was irregular.** Snapshots were usually two weeks apart, but there's a 10-month gap from December 2024 to October 2025, and the October 2025 snapshot has no county data.
- **Not every county appears every time.** About 1,430 counties show up at least once, but a single snapshot covers 965 to 1,265.
- **Some numbers look wrong and might be.** Genesee County, NY, shows $9.95 for an in-state call but $3.15 for out-of-state.

See [DATA_DICTIONARY.md](DATA_DICTIONARY.md) for the full list.

## Rebuilding the clean files

```
git clone https://github.com/Worth-Rises/PrisonJailTelecomData.git
python code/clean_rate_data.py PrisonJailTelecomData data
```

Requires Python with pandas. Run it again after Worth Rises publishes new snapshots.

## Source and credit

All data: Worth Rises, [Prison and Jail Telecom Data](https://github.com/Worth-Rises/PrisonJailTelecomData), #ConnectFamiliesNow. Prices are for a 15-minute call. This repository only reorganizes their published files; any errors introduced in cleaning are ours, not theirs.
