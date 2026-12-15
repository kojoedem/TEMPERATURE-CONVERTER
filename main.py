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

f_name = "fahrenheit"
c_name = "celsius"

temp_scale = input("input a temperature scale (celsius or fahrenheit): ")

if temp_scale == "celsius".lower() or temp_scale == "c".lower():
    temp_scale = c_name
elif temp_scale == "fahrenheit".lower() or temp_scale == "f".lower():
    temp_scale = f_name
else:
    print("there is no scale for your input")

c_f_input = int(input(f"Enter temperature in {temp_scale}: "))


print(celsius_to_fahrenheit(c_f_input))


