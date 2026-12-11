# Leap Year Checker (`is_leap`)

A clean, well-commented Python solution for checking whether a given year is a **leap year** in the Gregorian calendar (HackerRank *Write a function* challenge).

---

## Overview

In the Gregorian calendar, an extra day (February 29) is added to keep the calendar year synchronized with the astronomical year (~365.25 days). A year is a leap year if it satisfies the following rules:

1. **Divisible by 400** -> **Leap year** (`True`) — e.g., `2000`, `2400`
2. **Divisible by 100 (but not 400)** -> **Not a leap year** (`False`) — e.g., `1800`, `1900`, `2100`
3. **Divisible by 4 (but not 100)** -> **Leap year** (`True`) — e.g., `1996`, `2024`
4. **All other years** -> **Not a leap year** (`False`) — e.g., `1990`, `2023`

---

## File Structure

```text
.
├── leap_year.py   # Python implementation with inline comments
└── README.md      # Project documentation
