# Reginal Sales Analysis

A Python script that analyzes weekly regional sales data using built-in functions and a for loop to flag performance against the average.

---

## What's in the repo

- `hello_northstar.py` — main script; loads the sales dictionary, calculates sum, count, min, max, and average, then loops through each region to assign an `is_above_average` boolean
- `hello_northstar_text.txt` — terminal output captured from running the script
- `.gitignore`
- `hello_northstar_analysis.xlsx` - excel workbook sheet
- `README.md` — this file

---

## What I found

Total weekly sales across all five regions came to $63,200, with an average of $12,640 per region. The spread between the lowest and highest regions was significant — the top performer (East) brought in nearly double the bottom performer (South). Most regions fell below the average, meaning a small number of strong regions pulled the average up.

---

## Above vs. below average

| Region  | Sales   | Above average? |
|---------|---------|----------------|
| North   | $14,200 | True           |
| South   | $9,100  | False          |
| East    | $16,700 | True           |
| West    | $10,800 | False          |
| Central | $12,400 | False          |

**Above average:** North, East

**Below average:** South, West, Central
