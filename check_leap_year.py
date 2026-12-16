def is_leap_year(year):
    if year % 400 == 0 or (year % 100! = 0 and year %4 ==0):
        print(f"the year {year} is a leap year")
    else:
        print(f"the year {year} is not a leap year")

is_leap_year(2024)
is_leap_year(1900)
is_leap_year(2000)
is_leap_year(2023)