def fahrenheit_to_celsius(f):
     
    return (f - 32) * 5/9
if __name__ == "__main__":
    
    fahrenheit = 25.5

    celsius = fahrenheit_to_celsius(fahrenheit)

    print(f"{fahrenheit}°F = {celsius:.2f}°C") 