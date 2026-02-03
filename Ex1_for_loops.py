# -------------------------------------------
# Exercise 1: For Loops (Self-Guided Learning Version)
# -------------------------------------------
#
# GOAL:
# 1. Master repetition in Python using 'for' loops and 'range()'.
# 2. Practise the Core Git Workflow independently.
#
# CONCEPT:
# Loops allow you to repeat a block of code multiple times without rewriting it.
# - for i in range(5): Repeat an action a specific number of times.
# - for item in collection: Repeat an action for every item in a list or string.
#
# HOW TO USE THIS FILE:
# Read the comments carefully. They act as your virtual tutor.
# When you see "TODO", write your code in the space provided.
# Run the file frequently to check your progress!
# -------------------------------------------


# -------------------------------------------
# Task 1: The Repeater (Basic Range)
# -------------------------------------------
print("-------------------------------------------\n"
    + "Task 1: The Repeater\n"
    + "-------------------------------------------")

# EXPLANATION:
# The `range(x)` function generates numbers starting from 0 up to (but not including) x.
# For example, `range(3)` produces: 0, 1, 2.
# The variable (often called 'i') changes value with every loop iteration.

# SYNTAX EXAMPLE:
# for x in range(3):
#     print(f"This is number {x}")

# TODO:
# 1. Use a for loop with range() to print a message 5 times.
# 2. Inside the loop, print which repetition it is.
# 3. Use the loop variable (often called 'i') in your message.
#
# EXPECTED OUTPUT:
# Loop number 0
# Loop number 1
# Loop number 2
# Loop number 3
# Loop number 4

# Write your code below:


# -------------------------------------------
# Task 2: The Countdown (Range Parameters)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Task 2: The Countdown\n"
    + "-------------------------------------------")

# EXPLANATION:
# `range()` can take three parameters: range(start, stop, step).
# 1. start: The number to begin with (inclusive).
# 2. stop: The number to stop BEFORE (exclusive).
# 3. step: How much to add (or subtract) each time.
#
# IMPORTANT: To count from 1 to 10, you must use range(1, 11).
# If you use range(1, 10), it will stop at 9!

# SYNTAX EXAMPLE:
# for x in range(5, 0, -1):  # Counts 5, 4, 3, 2, 1
#     print(x)

# TODO:
# 1. Write a loop that counts UP from 1 to 10.
# 2. Print "Blast off!"
# 3. Write a second loop that counts DOWN from 10 to 1.
#    (Hint: Use a negative step e.g. range(10, 0, -1)).
#
# EXPECTED OUTPUT:
# 1
# 2
# ... (all numbers in between) ...
# 10
# Blast off!
# 10
# 9
# ...
# 1

# Write your code below:


# -------------------------------------------
# Task 3: User-Controlled Loop (Input & Logic)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Task 3: User-Controlled Loop\n"
    + "-------------------------------------------")

# EXPLANATION:
# You can use a variable inside `range()`.
# However, input() returns a String (text). You must convert it to an Integer (number).
# If you don't convert it, Python will give you a TypeError.

# SYNTAX EXAMPLE:
# max_count = int(input("Enter a number: "))
# for i in range(max_count):
#     print("Looping...")

# TODO:
# 1. Ask the user: "How many times should I loop?"
# 2. Convert their answer to an integer using int().
# 3. Use that number inside range() to repeat a message that many times.
# 4. Print the current loop number alongside the message.
#
# EXPECTED OUTPUT (If user types 3):
# Loop 0: Hello
# Loop 1: Hello
# Loop 2: Hello

# Write your code below:


# -------------------------------------------
# SAVING YOUR WORK
# -------------------------------------------
# Good practice: Save your work often.
# 1. Save this file.
# 2. Open the terminal.
# 3. Run:
#    git add Ex1_for_loops.py
#    git commit -m "Completed core for loop tasks"
#    git push origin main
# -------------------------------------------


# -------------------------------------------
# EXTENSION ACTIVITIES
# -------------------------------------------

# Extension 1: The Speller (Looping Strings)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Extension 1: The Speller\n"
    + "-------------------------------------------")

# EXPLANATION:
# You don't always need `range()`.
# If you have a string "Hello", you can loop directly over the letters.
# The variable 'char' will become 'H', then 'e', then 'l', etc.

# SYNTAX EXAMPLE:
# my_word = "Python"
# for letter in my_word:
#     print(letter)

# TODO:
# 1. Ask the user to enter a word.
# 2. Use a for loop to print each letter of that word on a separate line.

# Write your code below:


# Extension 2: The Even Number Generator (Steps)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Extension 2: The Even Number Generator\n"
    + "-------------------------------------------")

# EXPLANATION:
# The `step` parameter in range(start, stop, step) allows you to skip numbers.
# If you start at 0 and step by 2, you get even numbers: 0, 2, 4...

# SYNTAX EXAMPLE:
# # Prints 0, 5, 10
# for num in range(0, 15, 5):
#     print(num)

# TODO:
# 1. Ask the user to enter a maximum number.
# 2. Use range() to print all EVEN numbers from 0 up to that number.
#    (Remember: The 'stop' number needs to be 1 higher than the max if you want to include it).
#
# EXPECTED OUTPUT (If user types 6):
# 0
# 2
# 4
# 6

# Write your code below:


# Extension 3: The Name Cleaner (If inside For)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Extension 3: The Name Cleaner\n"
    + "-------------------------------------------")

# EXPLANATION:
# You can put an 'if' statement INSIDE a loop.
# This allows you to filter data—checking every single item one by one.

# SYNTAX EXAMPLE:
# sentence = "A B C"
# for char in sentence:
#     if char != " ":
#         print(char)

# TODO:
# 1. Ask the user for their full name (e.g. "Mary Ann").
# 2. Loop through the name one letter at a time.
# 3. Inside the loop, use an 'if' statement:
#    - IF the letter is NOT a space, print it.
#    - IF the letter IS a space, do nothing (skip it).
#
# EXPECTED OUTPUT (If user types "Mary Ann"):
# M
# a
# r
# y
# A
# n
# n

# Write your code below:


# -------------------------------------------
# SAVING YOUR WORK
# -------------------------------------------
# 1. Save this file.
# 2. Open the terminal.
# 3. Run:
#    git add Ex1_for_loops.py
#    git commit -m "Completed for loop extensions"
#    git push origin main
# -------------------------------------------


# -------------------------------------------
# ADVANCED ACTIVITY: The Times Table Generator
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "ADVANCED ACTIVITY: The Times Table Generator\n"
    + "-------------------------------------------")

# EXPLANATION:
# This combines Input, Integer Conversion, Loops, Math, and F-strings.
# You will loop numbers 1 through 10 (represented by 'i').
# You will multiply the user's number by 'i'.

# SYNTAX EXAMPLE:
# num = 5
# for i in range(1, 4):
#     total = num * i
#     print(f"{num} times {i} is {total}")

# TODO:
# 1. Ask the user for a number (e.g. 7).
# 2. Use a for loop to print that number's times table from 1 to 10.
# 3. Use f-strings to format the output nicely.
#
# EXPECTED OUTPUT (If user enters 3):
# 3 x 1 = 3
# 3 x 2 = 6
# ...
# 3 x 10 = 30

# Write your code below:


# -------------------------------------------
# SAVING YOUR WORK
# -------------------------------------------
# Congratulations on finishing the exercise!
# 1. Save this file.
# 2. Run:
#    git add Ex1_for_loops.py
#    git commit -m "Completed times table challenge"
#    git push origin main
# 3. Check GitHub to verify your code is there.
# -------------------------------------------
