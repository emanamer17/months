import calendar
def print_months():
    print("Months of the year:")
    for month in calendar.month_name:
        if month:  
            print(month)
print_months()
