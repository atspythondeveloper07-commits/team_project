# Function to convert Fahrenheit to Celsius
def convert_fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

# Main program
def main():
    print("🌡️ Fahrenheit to Celsius Converter 🌡️")
    print("--------------------------------------")
    
    # Ask the user for input
    try:
        # Allow multiple inputs separated by commas
        user_input = input("Enter Fahrenheit value(s) (separate multiple values with commas): ")
        
        # Split and convert to float
        fahrenheit_values = [float(value.strip()) for value in user_input.split(",")]
        
        # Convert and display results
        print("\nResults:")
        for f in fahrenheit_values:
            c = convert_fahrenheit_to_celsius(f)
            print(f"{f:.2f}°F = {c:.2f}°C")
        
        print("\n✅ Conversion complete!")
    
    except ValueError:
        print("❌ Invalid input! Please enter numeric values only.")

# Run the program
if __name__ == "__main__":
    main()
