print("🌡️ TEMPERATURE CONVERTER")
print("Convert temperatures easily!")
print("""     
              .-.
             (   )
              | |
              | |
              | |
             _| |_
            (_____)
            
            """)

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9



choice = input("""
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius

Enter your choice: """)

if choice == "1":
    celsius = int(input("input a celsuis temperature: "))
    print(f"your input: {celsius}\nconverted to: {celsius_to_fahrenheit(celsius)}")

elif choice == "2":
    fahrenheit = int(input("input a fahrenheit temperature: "))
    print(f"your input: {fahrenheit}\nconverted to: {fahrenheit_to_celsius(fahrenheit)}")

else:
    print("there is no temperature scale that matches your choice")

