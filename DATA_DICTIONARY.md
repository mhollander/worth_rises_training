# Data Dictionary

## Columns in the clean files

| Column | Meaning | Example |
|---|---|---|
| `snapshot_date` | The date the data was collected, taken from the folder name in the original repository | `2026-01-14` |
| `level` | `state` (state prison system), `county` (county jail), or `local` (city or other local facility). Only in `all_snapshots_clean.csv` | `county` |
| `state` | Two-letter state abbreviation. `FBOP` is the Federal Bureau of Prisons | `PA` |
| `county` | County name. Blank for state and most local rows | `Cambria` |
| `city` | City name for local facilities. Only in `all_snapshots_clean.csv` | `Birmingham` |
| `vendor` | The phone company serving that agency | `securus` |
| `in_state_price_15min` | Price in dollars of a 15-minute call to a number in the same state | `4.50` |
| `out_of_state_price_15min` | Price in dollars of a 15-minute call to a number in another state | `4.50` |

## Things to watch out for

**How prices were gathered**
- Prices come from the public rate calculators of the phone vendors. Worth Rises' scraper collects them; they are what vendors post, which may differ from what people pay.
- Vendors post prices by facility. Worth Rises groups facilities into agencies (a state, county, or city) and reports one price per agency. When a few facilities in an agency had a different price from the rest, those few were treated as outliers and dropped.
- Only one in-state price is recorded, even where a facility charges different prices for local and long-distance in-state calls.
- ViaPath prices before February 23, 2024 were calculated from rounded one-minute prices and may be slightly off.

**Counties without their own jail**
- Some counties send people to a regional or state facility. Those counties are listed with that facility's price. That's why all 14 Vermont counties share one price, and why some states show no difference between prison and county jail prices.

**Gaps and coverage**
- Snapshots were usually two weeks apart, but gaps range from 4 to 310 days.
- No snapshots exist between December 8, 2024 and October 14, 2025. The October 14, 2025 snapshot has state data only.
- Counties come and go between snapshots, and names aren't always spelled the same way, so matching a county across time takes care.

**Vendors**
- The original README says the data comes from three major vendors (Securus, ViaPath, and ICSolutions), but the files also list Reliance, Pay Tel, Amtel, Smart Communications, and NCIC.

**Numbers worth double-checking**
- Ohio's state prison price shows $3.15 in the April 25, 2023 snapshot only; every snapshot before and after shows $0.30.
- Genesee, Nassau, and Rockland counties in New York changed prices on the same dates, including a jump to $9.95 on February 23, 2024, the date of the ViaPath correction. Genesee's in-state price ($9.95) is three times its out-of-state price ($3.15).
- 173 counties in the latest snapshot have an in-state price higher than their out-of-state price.
