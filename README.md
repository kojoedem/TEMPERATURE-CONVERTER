# TEMPERATURE-CONVERTER


🌡️ Python Challenge 01: Temperature Converter

Welcome to your first Python challenge!

In this project, you will build a simple Temperature Converter application using Python.

Your goal is to create an application that converts temperatures between Celsius and Fahrenheit.

This challenge is designed to help you understand Python functions, user input, return values, and basic conditional statements.

🎯 Project Objective

Build a command-line temperature converter that allows users to:

Convert Celsius to Fahrenheit.
Convert Fahrenheit to Celsius.
Display the conversion results.

You are expected to write the Python code yourself.

🖥️ Application Banner

Use the following ASCII banner as the starting point for your application.

text
=========================================

       🌡️ TEMPERATURE CONVERTER

       Convert temperatures easily!

=========================================

              .-.
             (   )
              | |
              | |
              | |
             _| |_
            (_____)

=========================================


You are free to improve the design of the banner as you learn more about Python.

📋 Project Requirements
1. Create a Celsius to Fahrenheit Function

Create a function called:

celsius_to_fahrenheit()

The function should:

Accept a temperature in Celsius.
Convert it to Fahrenheit.
Return the converted temperature.

Use the following formula:

F = (C × 9/5) + 32

2. Create a Fahrenheit to Celsius Function

Create another function called:

fahrenheit_to_celsius()

The function should:

Accept a temperature in Fahrenheit.
Convert it to Celsius.
Return the converted temperature.

Use the following formula:

C = (F - 32) × 5/9

3. Create an Application Menu

Your application should display the following menu:

text
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius

Enter your choice:


Allow the user to select which conversion they want to perform.

4. Display the Result

After the conversion, display the original temperature and the converted temperature.

Example:

text
Enter temperature in Celsius: 25

25°C = 77.00°F

🛠️ Technical Requirements
Use Python 3.
Implement the two required functions.
Use function parameters and return values.
Use input() to receive user input.
Use conditional statements to handle menu selections.
Use print() to display the results.
Do not use external Python libraries.
📁 Expected Project Structure

Your repository should contain:

text
python-temperature-converter/
│
├── README.md
└── main.py

🚀 Getting Started
Clone this repository.
Open the project folder in your code editor.
Open main.py.
Write your Python implementation.
Run your application using:
bash
python main.py


If your system uses Python 3 through the python3 command:

bash
python3 main.py

🧪 Testing Your Application

Use the following values to test your functions.

Celsius	Expected Fahrenheit
0	32
10	50
25	77
37	98.6
100	212

Also test the reverse conversion using these values:

Fahrenheit	Expected Celsius
32	0
50	10
77	25
98.6	37
212	100
⭐ Bonus Challenges

Once you have completed the main requirements, challenge yourself with the following:

Add an option to convert Celsius to Kelvin.
Add an option to convert Fahrenheit to Kelvin.
Allow users to perform multiple conversions without restarting the application.
Add input validation to handle invalid entries.
Make your terminal application more attractive using ASCII art and terminal colors.

These challenges are optional. Focus on completing the main requirements first.

📤 Submission Guidelines

When you finish:

Test your application.
Commit your code to Git.
Push your changes to your GitHub branch.
Create a Pull Request for review.

Use meaningful commit messages.

Example:

bash
git add .
git commit -m "feat: implement temperature converter"
git push origin your-branch-name

📝 Assessment Criteria
Criteria	Marks
Correct Celsius to Fahrenheit function	25
Correct Fahrenheit to Celsius function	25
Proper use of functions and return values	20
Application menu and user interaction	15
Code readability	10
Successful GitHub submission	5
Total	100
💡 Final Advice

Don't rush to complete this challenge.

Take time to understand:

What a function is.
How function parameters work.
The difference between return and print().
How to call a function.
How conditional statements work.

You are encouraged to research, experiment, and learn independently.

Remember, the goal is not just to make the application work. The goal is to understand how you made it work.

Happy coding! 🚀
