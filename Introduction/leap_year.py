# Rule 2: Otherwise, if divisible by 100, it is NOT a leap year (e.g., 1900, 2100)
    elif year % 100 == 0:
        leap = False

    # Rule 3: Otherwise, if divisible by 4, it IS a leap year (e.g., 2024, 1996)
    elif year % 4 == 0:
        leap = True

    # Return the final True or False result
    return leap


# Read input year from the user and print the result
year = int(input())
print(is_leap(year))
