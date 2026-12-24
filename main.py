# Heading = """Commond Line Calculator & Unit Converter"""
# print(Heading)


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        print("Error : Division by zero is not Allowed")
        return None
    return a / b

def calculator():
    while True:
        print("--> Calculator Menu <--")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Back to Main Menu")

        try:
            choice = int(input("Enter the choice (1-4) :"))

            if choice not in (1, 2, 3, 4):
                print("Invalid choice! Please select 1-4.")
                continue

            num1 = int(input("Enter the first number: "))
            num2 = int(input("Enter the second number: "))

            if choice == 1:
                result = add(num1, num2)
                print(f"Result: {num1} + {num2} = {result}")

            elif choice == 2:
                result = subtract(num1, num2)
                print(f"Result: {num1} - {num2} = {result}")

            elif choice == 3:
                result = multiply(num1, num2)
                print(f"Result: {num1} * {num2} = {result}")

            elif choice == 4:
                result = divide(num1, num2)
                print(f"Result: {num1} / {num2} = {result}")

        except ValueError:
            print("Invalid input! Please enter a Number.")


#===================Unit Converter ===========================

#---------------- Temperature Converter ----------------------
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit

def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius


def temperature():
    while True:
        print("--> Temperature Menu <--")
        print("1.From Celsius to Fahrenheit")
        print("2.From Fahrenheit to Celsius")

        try:
            tem_choice = int(input("Enter the choice (1-2) :"))

            if tem_choice not in (1, 2):
                print("Invalid choice! Please select 1-2.")
                continue

            enter_temp_num = float(input("Enter the first number: "))

            if tem_choice == 1:
                result = celsius_to_fahrenheit(enter_temp_num)
                print(f"Result: {enter_temp_num}°C = {result:.2f}°F")

            elif tem_choice == 2:
                 result = fahrenheit_to_celsius(enter_temp_num)
                 print(f"Result: {enter_temp_num}°F = {result}°C")

        except ValueError:
            print("Invalid input! Please enter a valid number.")


#---------------- Distance Converter ----------------------
def kilometer_to_meter(kilometers):
    return kilometers * 1000

def meter_to_kilometer(meters):
    return meters / 1000

def miles_to_kilometers(miles):
    return miles * 1.60934

def kilometers_to_miles(kilometers):
    return kilometers / 1.60934

def distance_converter():
    while True:
        print("--> Distance Converter Menu <--")
        print("1. Kilometer to Meter")
        print("2. Meter to Kilometers")
        print("3. Miles to Kilometers")
        print("4. Kilometers to Miles")

        try:
            dist_choice = int(input("Enter the choice (1-4) :"))

            if dist_choice not in (1,2,3,4):
                print("You enter Invalid choice! Please select 1-4.")
                continue

            enter_distance = int(input("Enter the Distance: "))

            if dist_choice == 1:
                result = kilometer_to_meter(enter_distance)
                print(f"Result : {result}")

            elif dist_choice == 2:
                result = meter_to_kilometer(enter_distance)
                print(f"Result : {result}")

            elif dist_choice == 3:
                result = miles_to_kilometers(enter_distance)
                print(f"Result : {result}")

            elif dist_choice == 4:
                result = kilometers_to_miles(enter_distance)
                print(f"Result : {result}")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

#------------------------------ Weight Converter -----------------------------
def kilogram_to_gram(kg):
    return kg * 1000

def gram_to_kilogram(gram):
    return gram / 1000

def kilogram_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kilogram(pounds):
    return pounds / 2.20462

def weight_converter():
    while True:
        print("--> Weight Converter Menu <--")
        print("1. Kilogram to gram")
        print("2. Gram to kilogram")
        print("3. Kilogram to pounds")
        print("4. Pounds to kilogram")

        try:
            weight_choice = int(input("Enter the choice (1-4) :"))

            if weight_choice not in (1,2,3,4):
                print("You enter Invalid choice! Please select 1-4.")
                continue

            weight_val = int(input("Enter the weight : "))

            if weight_choice == 1:
                result = kilogram_to_gram(weight_val)
                print(f"Result : {result}g")

            elif weight_choice == 2:
                result = gram_to_kilogram(weight_val)
                print(f"Result : {result}K")

            elif weight_choice == 3:
                result = kilogram_to_pounds(weight_val)
                print(f"Result : {result} Pounds")

            elif weight_choice == 4:
                result = pounds_to_kilogram(weight_val)
                print(f"Result : {result}K")

        except ValueError:
            print("Invalid input! Please enter a valid weight.")


def main_menu():
    while True:
        print("--> Main Menu <--")
        print("1. Calculator")
        print("2. Temperature Converter")
        print("3. Distance Converter")
        print("4. Weight Converter")

        try:
            menu_choice = int(input("Enter the choice (1-3) :"))

            if menu_choice == 1:
                calculator()

            elif menu_choice == 2:
                temperature()

            elif menu_choice == 3:
                distance_converter()

            elif menu_choice == 4:
                weight_converter()
            else:
                print("Invalid choice! Please select 1-3.")

        except ValueError:
            print("Invalid input! Please enter a number.")

main_menu()
