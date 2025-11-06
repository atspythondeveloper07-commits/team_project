def miles_to_km(miles):
    return miles * 1.60934
#input from user
miles = float(input("Enter distance in miles: "))
#function call
kilometers = miles_to_km(miles)
print(f"{miles} miles = {kilometers} kilometers")