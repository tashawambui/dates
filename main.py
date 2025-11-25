import calendar

def display_months(year):
    print(f"Calendar information for the year {year}\n")
    
    # Check if the year is a leap year
    if calendar.isleap(year):
        print("This is a leap year!\n")
    else:
        print("This is not a leap year.\n")
    
    # Loop through all months
    for month in range(1, 13):
        month_name = calendar.month_name[month]
        days_in_month = calendar.monthrange(year, month)[1]
        
        print(f"{month}: {month_name} has {days_in_month} days")
        
        # Show the actual calendar for the month
        print(calendar.month(year, month))
        print("-" * 40)

# Example usage
year_input = int(input("Enter a year: "))
display_months(year_input)