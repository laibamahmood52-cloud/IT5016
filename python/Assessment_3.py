# Task 1:Input and Unique ID Generation
import random

def get_user_data():
    name = input("Enter your name: ")  #enter name
    age = input("Enter your age: ") #enter age
    return name, age

def generate_unique_id():
    unique_id = random.randint(10000000, 99999999)  # generate random uniqe id
    return unique_id

# Example of entering name, age:
name, age = get_user_data()
user_id = generate_unique_id()
print(f"Hello {name}, your unique ID is {user_id}.")

#Task 2: Mathematical Computations and Function Calls
def calculate_rectangle_area(length, width):
    return length * width

def get_dimensions():
    length = float(input("Enter length: ")) # enter length
    width = float(input("Enter width: ")) # enter width
    return length, width

# Call functions:
length, width = get_dimensions()
area = calculate_rectangle_area(length, width)  #calculae the rectangle area
print(f"The area of the rectangle is {area}.")

#Task 3: Conditions and Control Structures
def check_age_category(age):
    if age < 13:
        return "Child"
    elif 13 <= age < 20:
        return "Teenager"
    elif 20 <= age < 65:
        return "Adult"
    else:
        return "Senior"

# check for age and provide category:
age = int(input("Enter your age: "))  #enter age
category = check_age_category(age) # validate the age 
print(f"You are categorized as: {category}")

#Task 4: Calling Functions and Displaying Results
def main():
    # Call previous functions
    name, age_str = get_user_data()
    age = int(age_str)  # Convert age to integer
    user_id = generate_unique_id()
    print(f"User {name} with ID {user_id} has been registered.")

    length, width = get_dimensions()
    area = calculate_rectangle_area(length, width)
    print(f"Rectangle area: {area}")

    category = check_age_category(age)
    print(f"{name} is categorized as: {category}")

# When you get name, age from input that will convert it:

def get_user_data():
    name = input("Enter your name: ")
    age_str = input("Enter your age: ")
    return name, age_str
