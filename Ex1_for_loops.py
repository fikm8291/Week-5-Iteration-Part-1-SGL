# -------------------------------------------
# Exercise 1: For Loops
# -------------------------------------------
#
# GOAL:
# 1. Master repetition in Python using 'for' loops and 'range()'.
# 2. Practise the Core Git Workflow: Modifying files -> Staging -> Committing -> Pushing.
#
# CONCEPT:
# Loops allow you to repeat a block of code multiple times without rewriting it.
# - for i in range(5): Repeat an action a specific number of times.
# - for item in collection: Repeat an action for every item in a list or string.
#
# -------------------------------------------


# -------------------------------------------
# Task 1: The Repeater (Basic Range)
# -------------------------------------------
print("-------------------------------------------\n"
    + "Task 1: The Repeater\n"
    + "-------------------------------------------")

# TODO:
# 1. Use a for loop with range() to print a message 5 times.
# 2. Inside the loop, print which repetition it is (e.g. "Message number 0").
# 3. Use the loop variable (often called 'i') in your message.
#
# Hint:
# for i in range(5):
#     print(f"Loop number {i}")

# Write your code below:


# -------------------------------------------
# Task 2: The Countdown (Range Parameters)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Task 2: The Countdown\n"
    + "-------------------------------------------")

# TODO:
# 1. Write a loop that counts UP from 1 to 10.
#    (Hint: range(start, stop) - remember 'stop' is exclusive!)
# 2. Print "Blast off!"
# 3. Write a second loop that counts DOWN from 10 to 1.
#    (Hint: range(start, stop, step) - use a step of -1).

# Write your code below:


# -------------------------------------------
# Task 3: User-Controlled Loop (Input & Logic)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Task 3: User-Controlled Loop\n"
    + "-------------------------------------------")

# TODO:
# 1. Ask the user: "How many times should I loop?" (Convert to integer).
# 2. Use that number inside range() to repeat a message that many times.
# 3. Print the current loop number alongside the message.

# Write your code below:


# -------------------------------------------
# SAVING YOUR WORK
# -------------------------------------------
# You have completed the Core Tasks. Let's save.
# 1. Save this file (Ctrl+S or Cmd+S).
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

# TODO:
# 1. Ask the user to enter a word.
# 2. Use a for loop to print each letter of that word on a separate line.
#
# Hint: You can loop directly over a string:
# for letter in word:
#     print(letter)

# Write your code below:


# Extension 2: The Even Number Generator (Steps)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Extension 2: The Even Number Generator\n"
    + "-------------------------------------------")

# TODO:
# 1. Ask the user to enter a maximum number.
# 2. Use range(start, stop, step) to print all EVEN numbers from 0 up to that number.
#
# Hint: A step of 2 allows you to skip odd numbers.

# Write your code below:


# Extension 3: The Name Cleaner (If inside For)
# -------------------------------------------
print("\n-------------------------------------------\n"
    + "Extension 3: The Name Cleaner\n"
    + "-------------------------------------------")

# TODO:
# 1. Ask the user for their full name (e.g. "Mary Ann").
# 2. Loop through the name one letter at a time.
# 3. Inside the loop, use an 'if' statement:
#    - IF the letter is NOT a space, print it.
#    - IF the letter IS a space, do nothing (skip it).
#
# Result: The name should print vertically with no gaps.

# Write your code below:


# -------------------------------------------
# SAVING YOUR WORK
# -------------------------------------------
# You have completed the Extensions. Let's save.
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

# TODO:
# 1. Ask the user for a number (e.g. 7).
# 2. Use a for loop to print that number's times table from 1 to 10.
# 3. Use f-strings to format the output nicely.
#
# Expected Output (if user enters 3):
# 3 x 1 = 3
# 3 x 2 = 6
# ...
# 3 x 10 = 30

# Write your code below:


# -------------------------------------------
# SAVING YOUR WORK
# -------------------------------------------
# 1. Save this file.
# 2. Run:
#    git add Ex1_for_loops.py
#    git commit -m "Completed times table challenge"
#    git push origin main
# -------------------------------------------
