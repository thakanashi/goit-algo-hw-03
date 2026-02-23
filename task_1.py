from datetime import datetime

def get_days_from_today(date_string):
    try:
        today = datetime.today()
        
        target_date = datetime.strptime(date_string, "%Y-%m-%d")
        
        delta = today.date() - target_date.date()
        
        return delta.days
    
    except ValueError:
        print("Error: Incorrect date format. Expected YYYY-MM-DD.")
        return None

random_date = input("Enter a date (YYYY-MM-DD): ")
result = get_days_from_today(random_date)

if result is not None:
    print(f"Difference in days: {result}")