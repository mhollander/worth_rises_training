# Starter Prompts

Copy a prompt, replace anything in [brackets], and paste it into Claude after uploading the file named above it. After any chart appears, try changing it: "add a filter," "sort it the other way," "make it a bar chart."

## Everyone

**File:** `data/county_jails_2026-01-14.csv`

> I've attached a file of phone call prices in county jails from January 2026. Each row is one county. Make an interactive chart of the price of a 15-minute in-state call for every county in [your state], sorted from most to least expensive. When I hover over a bar, show the county name and phone company.

Then try:

> Add a dropdown so I can switch between states.

> In [your state], which phone company serves the most expensive counties?

**Check one number:** ask Claude for one county's price, then find that county in the CSV and compare.

## Stretch

**File:** `data/county_jails_2026-01-14.csv`

> Compare the phone companies in this file. Make a chart showing the median price of a 15-minute in-state call for each company and how many counties each one serves. Then tell me what else, besides the company, could explain the differences.

> Find counties where the in-state price is higher than the out-of-state price. List the ten with the biggest gap and suggest reasons it could be real or a data error.

**File:** `data/state_prisons_all_snapshots.csv`

> This file has state prison phone prices at 51 dates from July 2022 to January 2026. Make an interactive line chart where I can pick which states to show. Highlight states whose price dropped to $0.

## Advanced

**File:** `data/all_snapshots_clean.csv`

> This file has every state, county, and local phone price at 51 dates. Which counties changed price the most between the first and last snapshot? Only include counties that appear in both. Show me the top 15 and flag any that look like data errors.

**Files:** the two CSVs in `raw_example/`

> These are two raw files from the same dataset, published in 2022 and 2026. Write Python code that cleans both into one table with consistent columns, explain each step, and tell me what differs between the two formats.

## Writing your own prompt

A good prompt answers five questions:

1. **What's the question?** "How do county jail prices compare across phone companies?"
2. **What's it for?** "To pick a company to focus a campaign on."
3. **Who's the audience?** "Our campaign team" or "a reporter."
4. **What's good enough?** "Rough comparisons are fine" or "these numbers will be published."
5. **What form?** "An interactive chart," "a table," "three sentences."
