# Day 3: Variables, Data Types, and Input/Output
developer = input("Enter your name: ")
hackathon = "Atlassian Codegeist"
apps_planned = 1
version = 1.0
is_registered = True
print(f"\nDeveloper: {developer} (type: {type(developer).__name__})")
print(f"Challenge: {hackathon}")
print(f"Apps Planned: {apps_planned} (type: {type(apps_planned).__name__})")
print(f"Version: {version} (type: {type(version).__name__})")
print(f"Registered: {is_registered} (type: {type(is_registered).__name__})\n")
# Day 4: 5 Conditional & Loop Exercises
# Exercise 1: Check if a string is a palindrome
word = "radar"
print(f"Ex 1 - Is '{word}' a palindrome? {word == word[::-1]}")
# Exercise 2: Count even numbers in a list
nums = [12, 7, 18, 25, 30, 41, 44]
evens = sum(1 for x in nums if x % 2 == 0)
print(f"Ex 2 - Even count in {nums}: {evens}")
# Exercise 3: Temperature conversion (Celsius to Fahrenheit)
celsius = 37
fahrenheit = (celsius * 9/5) + 32
print(f"Ex 3 - {celsius}°C in Fahrenheit: {fahrenheit}°F")
# Exercise 4: Simple grade calculator
score = 88
if score >= 90:
    grade = "A+"
elif score >= 80:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"
print(f"Ex 4 - Score {score} -> Grade: {grade}")
# Exercise 5: Sum of squares of first 5 natural numbers
sq_sum = sum(i * i for i in range(1, 6))
print(f"Ex 5 - Sum of squares (1 to 5): {sq_sum}")