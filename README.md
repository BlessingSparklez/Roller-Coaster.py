# 🎢 Roller Coaster Ticketing System

## 📌 Project Overview

The Roller Coaster Ticketing System is a Python program that determines whether a person is eligible to ride a roller coaster based on their height.

It calculates ticket prices according to the rider's age and provides an optional photo service with additional charges based on the number of images taken.

## 🚀 Features

- Checks height eligibility before allowing a ride.
- Categorizes riders based on age.
- Assigns different ticket prices to children, youths, and adults.
- Offers an optional photo service.
- Calculates photo charges based on the number of images taken.
- Validates image input to prevent negative numbers and invalid entries.
- Calculates and displays the final bill.

## 📏 Height Requirement

| Height | Eligibility |
|---|---|
| 120 cm or above | Eligible to ride |
| Below 120 cm | Not eligible to ride |

## 🎟️ Ticket Pricing

| Age Group | Ticket Price |
|---|---:|
| Below 12 years | ₦500 |
| 12–18 years | ₦1,500 |
| Above 18 years | ₦3,000 |

## 📸 Photo Pricing

| Number of Images | Photo Price |
|---|---:|
| Below 5 images | ₦3,000 |
| 5 or more images | ₦7,000 |

Photos are optional. The photo charge is added to the final bill only when the rider selects `Y`.

## 🧮 How It Works

1. Welcomes the user to the roller coaster.
2. Requests the user's height.
3. Checks whether the user meets the minimum height requirement.
4. Requests the user's age if eligible.
5. Calculates the appropriate ticket price.
6. Asks whether the user wants photos.
7. Requests the number of images taken.
8. Validates the image count using a `while` loop and `try-except`.
9. Calculates the photo charge.
10. Displays the final bill.

## 🛠️ Technologies & Concepts Used

- Python 3
- Variables and Data Types
- User Input (`input()`)
- Type Conversion (`int()`)
- Conditional Statements (`if`, `elif`, `else`)
- Nested Conditional Statements
- While Loops
- Exception Handling (`try`, `except`)
- Input Validation
- String Methods (`.strip()`, `.upper()`)
- Arithmetic Operators
- F-Strings

## 💻 How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/BlessingSparklez/100-days-challenge.git
   ```

2. Navigate to the project directory:

   ```bash
   cd 100-days-challenge
   ```

3. Run the program:

   ```bash
   python rollercoaster.py
   ```

## 📚 What I Learned

Through this project, I practiced:

- Using nested conditional statements to handle multiple decisions.
- Applying logical conditions to determine eligibility.
- Using loops to repeatedly request valid input.
- Handling invalid user input with exception handling.
- Performing calculations using variables and arithmetic operators.
- Updating a running bill using the `+=` assignment operator.
- Combining multiple charges into a final payment.

## 🎯 100 Days of Python Challenge

This project is part of my **100 Days of Python Challenge**, where I am developing my programming skills through practical projects, problem-solving, and consistent practice.

---

**Author:** Blessing Sparklez

**Language:** Python 3

**Project:** Roller Coaster Ticketing System
