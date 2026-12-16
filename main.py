#--------- PRINT ASCII ART IN TERMINAL -----------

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

#-------- FUNCTIONS FOR TEMPERATURE -----------

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

#---------- LOOP TO KEEP THE QUESTION REPEATING --------

keep_asking = True
while keep_asking:
    choice = input("""
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
    
Enter your choice: """)

    #------------- INTERACTION BETWEEN USER ----------
    if choice == "1":
        celsius = int(input("input a celsuis temperature: "))
        print(f"your input: {celsius}\nconverted to: {celsius_to_fahrenheit(celsius)}°C")

    elif choice == "2":
        fahrenheit = int(input("input a fahrenheit temperature: "))
        print(f"your input: {fahrenheit}\nconverted to: {fahrenheit_to_celsius(fahrenheit)}°F")

    elif choice == "exit":
        keep_asking = False

    else:
        print("there is no temperature scale that matches your choice")

