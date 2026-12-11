# Function to check whether a given year is a leap year
def is_leap(year):
    # Initialize leap as False by default
    leap = False

    # Rule 1: If the year is divisible by 400, it IS a leap year (e.g., 2000, 2400)
    if year % 400 == 0:
        leap = True

    # Rule 2: Otherwise, if divisible by 100, it is NOT a leap year (e.g., 1900, 2100)
    elif year % 100 == 0:
        leap = False

    # Rule 3: Otherwise, if divisible by 4, it IS a leap year (e.g., 2024, 1996)
    elif year % 4 == 0:
        leap = True

    # Return the final True or False result
    return leap


# Read input year from the user and print the result
if __name__ == "__main__":
    year = int(input("Enter a year: "))
    print(is_leap(year))
