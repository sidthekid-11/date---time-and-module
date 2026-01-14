from datetime import date, time, datetime

today=date.today()
now=datetime.now()

print("Todays date is",today)
print("The date and time now is",now)

print("The datetime components are:",today.year,today.month,today.day)
