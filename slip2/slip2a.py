import calendar

def generate_calendar(year, month):
    # Create a TextCalendar instance
    cal = calendar.TextCalendar()

    # Generate and print the calendar for the specified month and year
    month_calendar = cal.formatmonth(year, month)
    print(month_calendar)

def main():
    # Get user input for year and month
    try:
        year = int(input("Enter year (e.g., 2023): "))
        month = int(input("Enter month (1-12): "))

        if 1 <= month <= 12:
            generate_calendar(year, month)
        else:
            print("Month must be between 1 and 12.")
    except ValueError:
        print("Please enter valid integers for year and month.")

if __name__ == "__main__":
    main()

