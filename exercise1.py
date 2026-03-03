def days_since_birthday(birthday):
    """
    Takes birthday as a string in "DD-MM-YYYY" format.
    Calculates how many days have passed since my birthday.
    """
    parts = birthday.split("-")
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])

    current_year = 2026

    first_complete_year = year + 1

    last_complete_year = current_year - 1

    # Count the total days
    total_days = 0

    for y in range(first_complete_year, last_complete_year + 1):
        # Check if the year is a leap year
        is_leap = False
        if y % 4 == 0:
            if y % 100 == 0:
                if y % 400 == 0:
                    is_leap = True
            else:
                is_leap = True

        # Add days for this year
        if is_leap:
            total_days = total_days + 366
        else:
            total_days = total_days + 365

    return total_days

result = days_since_birthday("03-05-2006")
print(f"Days since May 3rd, 2006: {result}")