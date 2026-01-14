def hotel_cost(days):
    return 200*days

def plane_ride_cost(city):
    if city == "Chandrapur":
        return 145
    elif city == "Nagpur":
        return 200
    elif city == "Mumbai":
        return 275
    elif city == "Delhi":
        return 250
    
def car_rental_cost(days):
    if days>=7:
        return 120*days
    elif days>=5:
        return 80*days
    elif days>=3:
        return 50*days
    
def trip_cost(city,days,spending_money):
    return hotel_cost(days) + car_rental_cost(days) + plane_ride_cost(city) + spending_money

print("The hotel cost will be: ", hotel_cost(8))
print("The car rental cost will be: ", car_rental_cost(6))
print("The plane ride cost will be: ", plane_ride_cost("Nagpur"))
print("The trip cost will be: ", trip_cost("Nagpur",7,450))

